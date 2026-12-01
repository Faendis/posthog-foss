def describe_clickhouse_rejection(*args: object, **kwargs: object) -> str:
    return ""


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
