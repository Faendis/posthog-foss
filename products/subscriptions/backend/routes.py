from posthog.api.routing import RouterRegistry


def register_routes(routers: RouterRegistry) -> None:
    from products.subscriptions.backend.presentation.views import (  # noqa: PLC0415
        SubscriptionDeliveryViewSet,
        SubscriptionViewSet,
    )

    subscriptions_router = routers.projects.register(
        r"subscriptions", SubscriptionViewSet, "project_subscriptions", ["team_id"]
    )
    subscriptions_router.register(
        r"deliveries",
        SubscriptionDeliveryViewSet,
        "project_subscription_deliveries",
        ["team_id", "subscription_id"],
    )
