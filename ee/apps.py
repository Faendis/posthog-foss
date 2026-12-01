from django.apps import AppConfig


class EEConfig(AppConfig):
    # The proprietary ee tree is not in this checkout. Migrations in posthog and
    # products still depend on ee nodes, and Django refuses to boot a management
    # command while any of those nodes is missing. The app has no models: the
    # migration modules exist so the graph can name the nodes, and they apply
    # nothing.
    name = "ee"
    default_auto_field = "django.db.models.BigAutoField"
