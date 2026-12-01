class MaxChatOpenAI:
    def __init__(self, *args: object, **kwargs: object) -> None:
        raise RuntimeError("PostHog AI is not available on this instance")


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
