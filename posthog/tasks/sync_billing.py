from celery import shared_task

from posthog.scoping_audit import skip_team_scope_audit


@shared_task(ignore_result=True, rate_limit="5/s")
@skip_team_scope_audit
def sync_members_to_billing(organization_id: str) -> None:
    return


@shared_task(ignore_result=True, rate_limit="5/s")
@skip_team_scope_audit
def sync_from_billing(organization_id: str) -> None:
    return
