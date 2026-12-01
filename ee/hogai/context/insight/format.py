def format_access_control_warnings(*args: object, **kwargs: object) -> str:
    return ""


def format_query_results_for_llm(*args: object, **kwargs: object) -> str:
    return ""


def format_warehouse_sync_warnings(*args: object, **kwargs: object) -> str:
    return ""


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
