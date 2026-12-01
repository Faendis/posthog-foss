from typing import cast

from django.apps import apps
from django.db import transaction
from django.db.models import QuerySet

from rest_framework import serializers, viewsets
from rest_framework.request import Request

from posthog.api.documentation import FeatureFlagConditionGroupSchemaSerializer
from posthog.api.routing import TeamAndOrgViewSetMixin
from posthog.api.shared import UserBasicSerializer
from posthog.models.user import User
from posthog.models.utils import strict_fetch

from products.access_control.backend.presentation.access_control import (
    AccessControlViewSetMixin,
    UserAccessControlSerializerMixin,
)
from products.feature_flags.backend.facade.filters import set_holdout

# The presentation layer cannot import the product's models. The app label is the one
# ExperimentsConfig registers, so the viewset still binds the same two models.
Experiment = apps.get_model("experiments", "Experiment")
ExperimentHoldout = apps.get_model("experiments", "ExperimentHoldout")

_FILTERS_HELP = (
    "Release-condition groups for the held-out population. "
    "The first group's rollout_percentage is the exclusion percentage copied onto each linked experiment flag. "
    "The server sets variant to holdout-{id}."
)


def _with_holdout_variant(filters: list, holdout_id: int) -> list:
    variant = f"holdout-{holdout_id}"
    normalized = []
    for group in filters:
        if isinstance(group, dict):
            normalized.append({**group, "variant": variant})
        else:
            normalized.append(group)
    return normalized


def _sync_linked_flags(holdout: ExperimentHoldout) -> None:
    experiments = Experiment.objects.filter(holdout_id=holdout.id).select_related("feature_flag")
    for experiment in experiments:
        flag = experiment.feature_flag
        if flag is None:
            continue
        flag.filters = set_holdout(
            flag.filters or {},
            holdout_id=holdout.id,
            exclusion_percentage=holdout.exclusion_percentage,
        )
        flag.save()


def delete_holdout_and_clear_flags(
    holdout: ExperimentHoldout, user: User | None = None, request: Request | None = None
) -> None:
    with transaction.atomic():
        experiments = Experiment.objects.filter(holdout_id=holdout.id).select_related("feature_flag")
        for experiment in experiments:
            flag = experiment.feature_flag
            if flag is not None:
                flag.filters = set_holdout(flag.filters or {}, holdout_id=None, exclusion_percentage=None)
                flag.save()
            experiment.holdout = None
            experiment.save(update_fields=["holdout"])
        holdout.delete()


class ExperimentHoldoutSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True, help_text="Unique identifier of this holdout.")
    name = serializers.CharField(max_length=400, help_text="Human-readable name for the holdout group.")
    description = serializers.CharField(
        max_length=400,
        required=False,
        allow_null=True,
        allow_blank=True,
        help_text="Optional description of what this holdout reserves and why.",
    )
    filters = FeatureFlagConditionGroupSchemaSerializer(
        many=True,
        required=False,
        help_text=_FILTERS_HELP,
    )
    created_by = UserBasicSerializer(read_only=True, help_text="User who created the holdout.")
    created_at = serializers.DateTimeField(read_only=True, help_text="When the holdout was created.")
    updated_at = serializers.DateTimeField(read_only=True, help_text="When the holdout was last updated.")

    def create(self, validated_data: dict[str, object]) -> ExperimentHoldout:
        team = self.context["get_team"]()
        request = self.context["request"]
        user = request.user if getattr(request.user, "is_authenticated", False) else None
        holdout = ExperimentHoldout.objects.create(team=team, created_by=user, **validated_data)
        if holdout.filters:
            holdout.filters = _with_holdout_variant(holdout.filters, holdout.id)
            holdout.save(update_fields=["filters", "updated_at"])
        return holdout

    def update(self, instance: ExperimentHoldout, validated_data: dict[str, object]) -> ExperimentHoldout:
        if "filters" in validated_data and validated_data["filters"] is not None:
            validated_data["filters"] = _with_holdout_variant(cast(list, validated_data["filters"]), instance.id)
        for field, value in validated_data.items():
            setattr(instance, field, value)
        with transaction.atomic():
            instance.save()
            if "filters" in validated_data:
                _sync_linked_flags(instance)
        return instance


class ExperimentHoldoutApiSerializer(UserAccessControlSerializerMixin, ExperimentHoldoutSerializer):
    pass


class ExperimentHoldoutViewSet(TeamAndOrgViewSetMixin, AccessControlViewSetMixin, viewsets.ModelViewSet):
    scope_object = "experiment_holdout"
    queryset = ExperimentHoldout.objects.all()
    serializer_class = ExperimentHoldoutApiSerializer

    def safely_get_queryset(self, queryset: QuerySet[ExperimentHoldout]) -> QuerySet[ExperimentHoldout]:
        queryset = queryset.select_related("created_by")
        if self.action == "list":
            return strict_fetch(queryset)
        return queryset

    def perform_destroy(self, instance: ExperimentHoldout) -> None:
        delete_holdout_and_clear_flags(instance, user=self.request.user, request=self.request)
