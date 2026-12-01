HOGQL_ERROR_CODES_BY_MESSAGE_PREFIX: list[tuple[str, str]] = []
HOGQL_INPUT_ERROR_CODES: set[str] = set()


class AssistantQueryExecutor:
    def __init__(self, *args: object, **kwargs: object) -> None:
        raise RuntimeError("PostHog AI query execution is not available on this instance")


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
