from rest_framework import serializers, viewsets
from rest_framework.request import Request
from rest_framework.response import Response

from posthog.api.routing import TeamAndOrgViewSetMixin

from ee.billing.quota_limiting import QuotaResource

_UNMETERED = ("limited", "usage", "limit")
_OPEN = {"limited": False, "usage": None, "limit": None}
_DESKTOP_COMPONENTS = (
    "posthog_code_token_credits",
    "sandbox_compute_credits",
    "sandbox_compute_cpu_millicore_seconds",
    "sandbox_compute_memory_mib_seconds",
)


class QuotaResourceLimitSerializer(serializers.Serializer):
    limited = serializers.BooleanField(help_text="True when this resource is over its quota. Always false here.")
    usage = serializers.FloatField(allow_null=True, help_text="Usage this period, or null when it is not metered.")
    limit = serializers.FloatField(allow_null=True, help_text="Quota for this resource, or null when it is unlimited.")


class QuotaLimitsResponseSerializer(serializers.Serializer):
    limited = serializers.DictField(
        child=QuotaResourceLimitSerializer(),
        help_text="Limit state for every quota resource. Nothing is limited on this instance.",
    )
    code_usage_billing_active = serializers.BooleanField(
        help_text="Whether PostHog Desktop usage is available. Always true on this instance."
    )


class QuotaLimitsViewSet(TeamAndOrgViewSetMixin, viewsets.ViewSet):
    scope_object = "project"
    serializer_class = QuotaLimitsResponseSerializer

    def list(self, request: Request, **kwargs) -> Response:
        limited = {resource.value: dict(_OPEN) for resource in QuotaResource}
        for name in _DESKTOP_COMPONENTS:
            limited[name] = dict(_OPEN)
        return Response(QuotaLimitsResponseSerializer({"limited": limited, "code_usage_billing_active": True}).data)
