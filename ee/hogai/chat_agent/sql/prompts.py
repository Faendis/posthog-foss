CORE_MEMORY_USAGE_INSTRUCTION = ""
HOGQL_QUERY_WRITING_RULES = ""


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
