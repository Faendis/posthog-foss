import os
import traceback
from collections.abc import Awaitable, Callable
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from opentelemetry.proto.collector.metrics.v1.metrics_service_pb2 import ExportMetricsServiceRequest
from opentelemetry.proto.common.v1.common_pb2 import AnyValue, KeyValue
from opentelemetry.proto.metrics.v1 import metrics_pb2
from opentelemetry.proto.resource.v1.resource_pb2 import Resource

load_dotenv(Path(__file__).resolve().with_name(".env"))

HOST = os.environ.get("POSTHOG_HOST", "http://localhost:8010").rstrip("/")
PROJECT_TOKEN = os.environ.get("POSTHOG_PROJECT_TOKEN", "")
DISTINCT_ID = os.environ.get("DEMO_DISTINCT_ID", "demo-user")

requests_total = 0

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.environ.get("DEMO_WEB_ORIGIN", "http://localhost:3000")],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def count_and_capture(request: Request, call_next: Callable[[Request], Awaitable]):
    global requests_total
    requests_total += 1
    try:
        return await call_next(request)
    except Exception as exc:
        _capture_exception(exc, request.headers.get("x-distinct-id", DISTINCT_ID))
        return JSONResponse({"detail": "demo crash"}, status_code=500)
    finally:
        _export_gauge(requests_total)


def _capture(distinct_id: str, event: str, properties: dict | None = None) -> None:
    if not PROJECT_TOKEN:
        return
    body = {
        "api_key": PROJECT_TOKEN,
        "event": event,
        "distinct_id": distinct_id,
        "properties": {"$lib": "posthog-python", **(properties or {})},
    }
    try:
        httpx.post(f"{HOST}/capture/", json=body, timeout=5)
    except httpx.HTTPError:
        return


def _capture_exception(exc: BaseException, distinct_id: str) -> None:
    frames = [
        {
            "platform": "python",
            "filename": frame.filename,
            "function": frame.name,
            "lineno": frame.lineno,
        }
        for frame in traceback.extract_tb(exc.__traceback__)
    ]
    _capture(
        distinct_id,
        "$exception",
        {
            "$exception_type": type(exc).__name__,
            "$exception_message": str(exc),
            "$exception_level": "error",
            "$exception_list": [
                {
                    "type": type(exc).__name__,
                    "value": str(exc),
                    "mechanism": {"handled": True, "synthetic": False},
                    "stacktrace": {"type": "raw", "frames": frames},
                }
            ],
        },
    )


def _export_gauge(value: int) -> None:
    if not PROJECT_TOKEN:
        return
    point = metrics_pb2.NumberDataPoint(
        attributes=[KeyValue(key="route", value=AnyValue(string_value="demo"))],
        as_double=float(value),
    )
    metric = metrics_pb2.Metric(name="demo_requests_total")
    metric.gauge.data_points.append(point)
    request = ExportMetricsServiceRequest()
    resource_metrics = request.resource_metrics.add()
    resource_metrics.resource.CopyFrom(
        Resource(attributes=[KeyValue(key="service.name", value=AnyValue(string_value="self-host-demo"))])
    )
    scope = resource_metrics.scope_metrics.add()
    scope.scope.name = "self-host-demo"
    scope.metrics.append(metric)
    try:
        httpx.post(
            f"{HOST}/i/v1/metrics",
            content=request.SerializeToString(),
            headers={"Authorization": f"Bearer {PROJECT_TOKEN}", "Content-Type": "application/x-protobuf"},
            timeout=5,
        )
    except httpx.HTTPError:
        return


@app.get("/demo/health")
def health():
    return {"ok": True, "distinct_id": DISTINCT_ID}


@app.post("/demo/event")
def server_event(body: dict):
    distinct_id = body.get("distinct_id") or DISTINCT_ID
    _capture(distinct_id, body.get("event", "demo_server_event"), body.get("properties") or {})
    return {"distinct_id": distinct_id}


@app.post("/demo/crash")
def crash():
    raise RuntimeError("demo api crash")
