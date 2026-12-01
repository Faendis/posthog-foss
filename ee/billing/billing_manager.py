from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum


class PrepaidCreditState(StrEnum):
    NONE = "none"
    PENDING = "pending"
    ACTIVE = "active"


class StartupProgramLabel(StrEnum):
    STARTUP = "Startup"
    YC = "YC"


@dataclass
class OrganizationFundingStatus:
    startup_program_label: str | None = None
    prepaid_credit_state: PrepaidCreditState = PrepaidCreditState.NONE


class FundingStatusUnavailable(Exception):
    pass


class BillingServiceResponseError(Exception):
    pass


class BillingServiceOpenInvoicesError(BillingServiceResponseError):
    pass


class BillingManager:
    def __init__(self, license: object = None, user: object = None, *args: object, **kwargs: object) -> None:
        self.license = license
        self.user = user

    def get_funding_status(self, organization: object = None) -> OrganizationFundingStatus:
        return OrganizationFundingStatus()

    def get_billing(self, *args: object, **kwargs: object) -> dict:
        return {}

    def get_billing_read_only(self, *args: object, **kwargs: object) -> dict:
        return {}

    def get_limiting(self, *args: object, **kwargs: object) -> dict:
        return {}

    def __getattr__(self, name: str) -> Callable[..., None]:
        def _noop(*args: object, **kwargs: object) -> None:
            return None

        return _noop


def build_billing_token(*args: object, **kwargs: object) -> None:
    return None


def get_most_recent_owner(*args: object, **kwargs: object) -> None:
    return None


def handle_billing_service_error(*args: object, **kwargs: object) -> None:
    return None


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
