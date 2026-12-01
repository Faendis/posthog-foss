#!/usr/bin/env python3
"""Create the demo flag and experiment on a running PostHog instance."""

import os
import sys

import httpx

HOST = os.environ["POSTHOG_HOST"].rstrip("/")
PROJECT_ID = os.environ["POSTHOG_PROJECT_ID"]
TOKEN = os.environ["POSTHOG_PERSONAL_API_KEY"]
API = f"{HOST}/api/projects/{PROJECT_ID}"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}


def main() -> int:
    with httpx.Client(headers=HEADERS, timeout=30) as client:
        flag = client.post(
            f"{API}/feature_flags/",
            json={
                "key": "demo-banner",
                "name": "Demo banner",
                "active": True,
                "filters": {"groups": [{"properties": [], "rollout_percentage": 100}]},
            },
        )
        sys.stdout.write(f"flag {flag.status_code} {flag.text}\n")
        experiment = client.post(
            f"{API}/experiments/",
            json={
                "name": "Demo checkout",
                "feature_flag_key": "demo-checkout",
                "metrics": [
                    {
                        "kind": "ExperimentMetric",
                        "metric_type": "mean",
                        "uuid": "demo-checkout-completed",
                        "source": {"kind": "EventsNode", "event": "demo_checkout_completed"},
                    }
                ],
            },
        )
        sys.stdout.write(f"experiment {experiment.status_code} {experiment.text}\n")
    return 0 if flag.status_code < 300 and experiment.status_code < 300 else 1


if __name__ == "__main__":
    sys.exit(main())
