def test_self_host_boot_imports():
    # pytest-django has already called django.setup(). These three imports are the process entrypoints.
    import posthog.urls
    import posthog.celery
    import posthog.temporal.schedule

    assert posthog.urls is not None
    assert posthog.celery is not None
    assert posthog.temporal.schedule is not None
