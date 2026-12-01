from collections.abc import Callable
from enum import StrEnum


class QuotaResource(StrEnum):
    EVENTS = "events"
    RECORDINGS = "recordings"
    ROWS_EXPORTED = "rows_exported"
    ROWS_SYNCED = "rows_synced"
    FEATURE_FLAG_REQUESTS = "feature_flag_requests"
    LLM_EVENTS = "llm_events"
    AI_CREDITS = "ai_credits"
    POSTHOG_CODE_CREDITS = "posthog_code_credits"
    SIGNALS_SPEND_CREDITS = "signals_spend_credits"
    SIGNALS_CREDITS = "signals_credits"
    EXCEPTIONS = "exceptions"
    API_QUERIES = "api_queries"
    REPLAY_VISION_CREDITS = "replay_vision_credits"


class QuotaLimitingCaches(StrEnum):
    QUOTA_LIMITER_CACHE_KEY = "@posthog:quota-limiting:"


GRACE_PERIOD_EXEMPT_RESOURCES = frozenset(
    {
        QuotaResource.AI_CREDITS,
        QuotaResource.POSTHOG_CODE_CREDITS,
        QuotaResource.SIGNALS_SPEND_CREDITS,
        QuotaResource.SIGNALS_CREDITS,
        QuotaResource.REPLAY_VISION_CREDITS,
    }
)


class QuotaLimitingRunResult:
    def __init__(self, **kwargs: object) -> None:
        self.__dict__.update(kwargs)


class _NeverLimited(dict):
    def __getitem__(self, key: object) -> bool:
        return False


class _RedisPipe:
    def __init__(self) -> None:
        self._calls = 0

    def zscore(self, *args: object, **kwargs: object) -> None:
        self._calls += 1
        return None

    def execute(self) -> list[None]:
        result: list[None] = [None] * self._calls
        self._calls = 0
        return result

    def __getattr__(self, name: str) -> Callable[..., "_RedisPipe"]:
        def _call(*args: object, **kwargs: object) -> "_RedisPipe":
            return self

        return _call


class _Redis:
    def pipeline(self) -> _RedisPipe:
        return _RedisPipe()

    def zscore(self, *args: object, **kwargs: object) -> None:
        return None

    def zrangebyscore(self, *args: object, **kwargs: object) -> list:
        return []

    def __getattr__(self, name: str) -> Callable[..., None]:
        def _call(*args: object, **kwargs: object) -> None:
            return None

        return _call


def get_client(*args: object, **kwargs: object) -> _Redis:
    return _Redis()


def is_team_limited(*args: object, **kwargs: object) -> bool:
    return False


def is_team_over_ai_credit_budget(*args: object, **kwargs: object) -> bool:
    return False


def is_team_over_credit_budget(*args: object, **kwargs: object) -> bool:
    return False


def list_limited_team_attributes(*args: object, **kwargs: object) -> list:
    return []


def list_team_attributes_in_zset(*args: object, **kwargs: object) -> list:
    return []


def get_team_limited_until(*args: object, **kwargs: object) -> dict:
    return {}


def get_teams_limited_until(tokens: list | tuple | None = None, *args: object, **kwargs: object) -> dict:
    return {token: {} for token in (tokens or [])}


def get_fresh_team_limited_resources(*args: object, **kwargs: object) -> _NeverLimited:
    return _NeverLimited()


def add_limited_team_tokens(*args: object, **kwargs: object) -> None:
    return None


def remove_limited_team_tokens(*args: object, **kwargs: object) -> None:
    return None


def replace_limited_team_tokens(*args: object, **kwargs: object) -> None:
    return None


def dispatch_recordings_remote_config_sync(*args: object, **kwargs: object) -> None:
    return None


def update_organization_usage_fields(*args: object, **kwargs: object) -> None:
    return None


def update_all_orgs_billing_quotas(*args: object, **kwargs: object) -> None:
    return None


def sync_deactivated_org_flags_limit(*args: object, **kwargs: object) -> None:
    return None


def _project_llm_gateway_quota_for_org(*args: object, **kwargs: object) -> None:
    return None


def _aggregate_quota_usage(*args: object, **kwargs: object) -> dict:
    return {}


def _iter_quota_organizations(*args: object, **kwargs: object) -> list:
    return []


def team_quota_snapshot(*args: object, **kwargs: object) -> dict:
    return {"limited": {}}


def self_driving_quota_resource(*args: object, **kwargs: object) -> QuotaResource:
    return QuotaResource.SIGNALS_CREDITS


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
