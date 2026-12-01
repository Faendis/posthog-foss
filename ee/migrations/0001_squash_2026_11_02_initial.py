import django.db.models.deletion
from django.db import migrations, models
from django.db.models import Q

import posthog.models.utils


class Migration(migrations.Migration):
    dependencies = []

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.CreateModel(
                    name="Role",
                    fields=[
                        (
                            "id",
                            models.UUIDField(
                                default=posthog.models.utils.UUIDT,
                                editable=False,
                                primary_key=True,
                                serialize=False,
                            ),
                        ),
                        ("name", models.CharField(max_length=200)),
                        (
                            "organization_access_level",
                            models.SmallIntegerField(
                                blank=True,
                                choices=[(8, "administrator")],
                                null=True,
                            ),
                        ),
                        ("created_at", models.DateTimeField(auto_now_add=True)),
                        (
                            "feature_flags_access_level",
                            models.PositiveSmallIntegerField(
                                choices=[(21, "Can only view"), (37, "Can always edit")],
                                default=37,
                            ),
                        ),
                        (
                            "created_by",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.SET_NULL,
                                related_name="roles",
                                related_query_name="role",
                                to="posthog.user",
                            ),
                        ),
                        (
                            "organization",
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="roles",
                                related_query_name="role",
                                to="posthog.organization",
                            ),
                        ),
                    ],
                    options={
                        "constraints": [
                            models.UniqueConstraint(fields=("organization", "name"), name="unique_role_name"),
                            models.CheckConstraint(
                                condition=Q(organization_access_level__isnull=True) | Q(organization_access_level=8),
                                name="role_org_access_level_admin_or_null",
                            ),
                        ],
                    },
                ),
                migrations.CreateModel(
                    name="RoleMembership",
                    fields=[
                        (
                            "id",
                            models.UUIDField(
                                default=posthog.models.utils.UUIDT,
                                editable=False,
                                primary_key=True,
                                serialize=False,
                            ),
                        ),
                        ("joined_at", models.DateTimeField(auto_now_add=True)),
                        ("updated_at", models.DateTimeField(auto_now=True)),
                        (
                            "organization_member",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="role_memberships",
                                related_query_name="role_membership",
                                to="posthog.organizationmembership",
                            ),
                        ),
                        (
                            "role",
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="roles",
                                related_query_name="role",
                                to="ee.role",
                            ),
                        ),
                        (
                            "user",
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="role_memberships",
                                related_query_name="role_membership",
                                to="posthog.user",
                            ),
                        ),
                    ],
                    options={
                        "constraints": [
                            models.UniqueConstraint(fields=("role", "user"), name="unique_user_and_role"),
                        ],
                    },
                ),
                migrations.AddField(
                    model_name="role",
                    name="members",
                    field=models.ManyToManyField(through="ee.RoleMembership", to="posthog.user"),
                ),
                migrations.CreateModel(
                    name="AccessControl",
                    fields=[
                        (
                            "id",
                            models.UUIDField(
                                default=posthog.models.utils.UUIDT,
                                editable=False,
                                primary_key=True,
                                serialize=False,
                            ),
                        ),
                        ("access_level", models.CharField(max_length=32)),
                        ("resource", models.CharField(max_length=32)),
                        ("resource_id", models.CharField(max_length=36, null=True)),
                        ("created_at", models.DateTimeField(auto_now_add=True)),
                        ("updated_at", models.DateTimeField(auto_now=True)),
                        (
                            "created_by",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.SET_NULL,
                                to="posthog.user",
                            ),
                        ),
                        (
                            "organization_member",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="access_controls",
                                related_query_name="access_controls",
                                to="posthog.organizationmembership",
                            ),
                        ),
                        (
                            "role",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="access_controls",
                                related_query_name="access_controls",
                                to="ee.role",
                            ),
                        ),
                        (
                            "team",
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="access_controls",
                                related_query_name="access_controls",
                                to="posthog.team",
                            ),
                        ),
                    ],
                    options={
                        "constraints": [
                            models.UniqueConstraint(
                                fields=("resource", "resource_id", "team", "organization_member", "role"),
                                name="unique resource per target",
                            ),
                        ],
                    },
                ),
                migrations.CreateModel(
                    name="OrganizationResourceAccess",
                    fields=[
                        (
                            "id",
                            models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID"),
                        ),
                        (
                            "resource",
                            models.CharField(
                                choices=[
                                    ("feature flags", "feature flags"),
                                    ("experiments", "experiments"),
                                    ("cohorts", "cohorts"),
                                    ("data management", "data management"),
                                    ("session recordings", "session recordings"),
                                    ("insights", "insights"),
                                    ("dashboards", "dashboards"),
                                ],
                                max_length=32,
                            ),
                        ),
                        (
                            "access_level",
                            models.PositiveSmallIntegerField(
                                choices=[(21, "Can only view"), (37, "Can always edit")],
                                default=37,
                            ),
                        ),
                        ("created_at", models.DateTimeField(auto_now_add=True)),
                        ("updated_at", models.DateTimeField(auto_now=True)),
                        (
                            "created_by",
                            models.ForeignKey(
                                null=True,
                                on_delete=django.db.models.deletion.SET_NULL,
                                to="posthog.user",
                            ),
                        ),
                        (
                            "organization",
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name="resource_access",
                                to="posthog.organization",
                            ),
                        ),
                    ],
                    options={
                        "constraints": [
                            models.UniqueConstraint(
                                fields=("organization", "resource"),
                                name="unique resource per organization",
                            ),
                        ],
                    },
                ),
            ],
        )
    ]
