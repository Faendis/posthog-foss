from posthog.api.routing import RouterRegistry

from products.groups.backend.presentation.views import GroupsTypesViewSet, GroupsViewSet


def register_routes(routers: RouterRegistry) -> None:
    routers.projects.register(r"groups", GroupsViewSet, "project_groups", ["team_id"])
    routers.projects.register(r"groups_types", GroupsTypesViewSet, "project_groups_types", ["project_id"])
