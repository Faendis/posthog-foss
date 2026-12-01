def is_privacy_mode_enabled(*args: object, **kwargs: object) -> bool:
    return False


def is_core_memory_disabled(*args: object, **kwargs: object) -> bool:
    return False


def has_conversation_task_mirror_feature_flag(*args: object, **kwargs: object) -> bool:
    return False


def __getattr__(name: str) -> type:
    from posthog.settings.ee_stub import stub_symbol

    return stub_symbol(f"{__name__}.{name}")
