from posthog.clickhouse.client.connection import NodeRole
from posthog.clickhouse.client.migration_tools import run_sql_with_exceptions
from posthog.models.usage_ingestion.billing_usage_records import (
    BILLING_USAGE_RECORDS_DATA_TABLE_SQL,
    BILLING_USAGE_RECORDS_MV_SQL,
    DISTRIBUTED_BILLING_USAGE_RECORDS_TABLE_SQL,
    KAFKA_BILLING_USAGE_RECORDS_TABLE_SQL,
    WRITABLE_BILLING_USAGE_RECORDS_TABLE_SQL,
)

# A Kafka table takes its settings only at creation. The US and EU nodes already run the settings
# of KAFKA_BILLING_USAGE_RECORDS_TABLE_SQL, so this migration does not drop the table or the view.
# 0396_drop_billing_usage_records removed the storage tables and is no longer in the tree, so a
# database that applied that drop has nothing for the view to write to. Every statement is
# IF NOT EXISTS and leaves a database that still has the tables alone.
operations = [
    run_sql_with_exceptions(BILLING_USAGE_RECORDS_DATA_TABLE_SQL(), node_roles=[NodeRole.AUX]),
    run_sql_with_exceptions(DISTRIBUTED_BILLING_USAGE_RECORDS_TABLE_SQL(), node_roles=[NodeRole.DATA]),
    run_sql_with_exceptions(WRITABLE_BILLING_USAGE_RECORDS_TABLE_SQL(), node_roles=[NodeRole.INGESTION_SMALL]),
    run_sql_with_exceptions(KAFKA_BILLING_USAGE_RECORDS_TABLE_SQL(), node_roles=[NodeRole.INGESTION_SMALL]),
    run_sql_with_exceptions(BILLING_USAGE_RECORDS_MV_SQL(), node_roles=[NodeRole.INGESTION_SMALL]),
]
