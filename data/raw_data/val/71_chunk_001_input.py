import json
import os
import re
import time

import boto3
import urllib3

REGION = "us-east-1"
S3_BUCKET = "de-copilot-s3"
ATHENA_OUTPUT = f"s3://{S3_BUCKET}/athena-results/"
DEFAULT_PII_COLUMNS = ["name", "email", "phone_number", "salary", "ssn", "credit_card"]

http = urllib3.PoolManager()
s3_client = boto3.client("s3")
glue_client = boto3.client("glue", region_name=REGION)
athena_client = boto3.client("athena", region_name=REGION)


def is_primary_key(column):
    comment = column.get("Comment", "").lower()
    return "pk" in comment or "primary_key" in comment


def is_foreign_key(column):
    comment = column.get("Comment", "").lower()
    return "fk" in comment or "foreign_key" in comment


def build_schema_column(column, is_partition=False):
    return {
        "name": column["Name"],
        "type": column["Type"],
        "nullable": not is_primary_key(column),
        "partition_key": is_partition,
        "primary_key": is_primary_key(column) and not is_partition,
        "foreign_key": is_foreign_key(column) and not is_partition,
        "comments": column.get("Comment", ""),
    }


def glue_metadata(database, table, region):
    try:
        response = glue_client.get_table(DatabaseName=database, Name=table)
        table_definition = response["Table"]
        user_defined_pii = []
        schema = []
        for column in table_definition["StorageDescriptor"]["Columns"]:
            if "pii_column" in column.get("Comment", "").lower():
                user_defined_pii.append(column["Name"])
            schema.append(build_schema_column(column))
        for partition_column in table_definition.get("PartitionKeys", []):
            schema.append(build_schema_column(partition_column, is_partition=True))
        return {"table_name": table_definition["Name"], "database": table_definition["DatabaseName"], "schema": schema}, user_defined_pii
    except Exception as exc:
        print("error in glue_metadata:", str(exc))
        return {}, []
