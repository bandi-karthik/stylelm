import json
import sys

import boto3
import pyspark.sql.functions as functions
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext

args = getResolvedOptions(sys.argv, ["JOB_NAME", "table"])
DATABASE = "copilot_demo"
TABLE_NAME = args["table"]
INPUT_PATH = f"s3://de-copilot-s3/data/incoming/{TABLE_NAME}.csv"
CONTRACT_BUCKET = "de-copilot-s3"
CONTRACT_KEY = f"contracts/{TABLE_NAME}.json"
VALID_RECORDS_OUTPUT = f"s3://de-copilot-s3/data/processed/{TABLE_NAME}/"
INVALID_RECORDS_OUTPUT = f"s3://de-copilot-s3/data/error/{TABLE_NAME}_error/"

spark_context = SparkContext()
glue_context = GlueContext(spark_context)
spark = glue_context.spark_session
job = Job(glue_context)
job.init(args["JOB_NAME"], args)


def load_table_dtypes(database, table):
    glue_client = boto3.client("glue")
    table_info = glue_client.get_table(DatabaseName=database, Name=table)
    dtype_map = {}
    for column in table_info["Table"]["StorageDescriptor"]["Columns"]:
        dtype_map[column["Name"]] = column["Type"]
    for column in table_info["Table"].get("PartitionKeys", []):
        dtype_map[column["Name"]] = column["Type"]
    return dtype_map


def build_dtype_rules(dtype_map):
    dtype_rules = []
    for column_name, target_type in dtype_map.items():
        if not target_type:
            continue
        base_type = target_type.strip().lower().split("(")[0]
        if base_type in {"string", "varchar", "char"}:
            continue
        if base_type == "date":
            spark_expression = f"{column_name} IS NULL OR to_date({column_name}, 'yyyy-MM-dd') IS NOT NULL"
        else:
            spark_expression = f"{column_name} IS NULL OR CAST({column_name} AS {target_type}) IS NOT NULL"
        dtype_rules.append({
            "column": column_name,
            "rule_type": "dtype",
            "condition": target_type,
            "severity": "ERROR",
            "action": "FAIL_JOB",
            "description": f"value in {column_name} must be a valid {target_type}",
            "spark_exp": spark_expression,
        })
    return dtype_rules
