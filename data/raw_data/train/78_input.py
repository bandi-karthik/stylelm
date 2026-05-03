import json
import sys

import boto3
import pyspark.sql.functions as f
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext


args = getResolvedOptions(sys.argv, ["JOB_NAME", "table"])

DATABASE = "copilot_demo"
TABLE = args["table"]
BUCKET = "de-copilot-s3"
CONTRACT_KEY = f"contracts/{TABLE}.json"

INPUT_PATH = f"s3://{BUCKET}/data/incoming/{TABLE}.csv"
VALID_RECORDS_OUTPUT = f"s3://{BUCKET}/data/processed/{TABLE}/"
INVALID_RECORDS_OUTPUT = f"s3://{BUCKET}/data/error/{TABLE}_error/"

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args["JOB_NAME"], args)


def load_source_dataframe():
    return spark.read.option("header", "true").option("inferschema", "false").csv(INPUT_PATH)


def load_glue_column_types(database, table):
    glue_client = boto3.client("glue")
    table_response = glue_client.get_table(DatabaseName=database, Name=table)

    column_types = {}
    for column in table_response["Table"]["StorageDescriptor"]["Columns"]:
        column_types[column["Name"]] = column["Type"]

    for column in table_response["Table"].get("PartitionKeys", []):
        column_types[column["Name"]] = column["Type"]

    return column_types


def build_dtype_rules(column_types):
    rules = []

    for column, target_type in column_types.items():
        if not target_type:
            continue

        normalized_type = target_type.strip().lower()
        base_type = normalized_type.split("(")[0]

        if base_type in ["string", "varchar", "char"]:
            continue

        if base_type == "date":
            spark_expression = f"{column} IS NULL OR to_date({column}, 'yyyy-MM-dd') IS NOT NULL"
        else:
            spark_expression = f"{column} IS NULL OR CAST({column} AS {target_type}) IS NOT NULL"

        rules.append(
            {
                "column": column,
                "rule_type": "dtype",
                "condition": target_type,
                "severity": "ERROR",
                "action": "FAIL_JOB",
                "description": f"value in {column} must be a valid {target_type}",
                "spark_exp": spark_expression,
            }
        )

    return rules


def load_contract_rules(bucket, key):
    s3_client = boto3.client("s3")
    response = s3_client.get_object(Bucket=bucket, Key=key)
    contract = json.loads(response["Body"].read().decode("utf-8"))
    return contract.get("data_quality", {}).get("rules", [])


def keep_executable_rule(rule):
    column = rule.get("column", "")
    rule_type = rule.get("rule_type", "")
    spark_expression = rule.get("spark_exp")

    if not spark_expression:
        return False
    if column.upper() == "__TABLE__":
        return False
    if rule_type in ("pk", "fk"):
        return False
    if spark_expression.lower() == "true":
        return False

    return True


def apply_rules(df, rules):
    error_columns = []
    severity_columns = []

    for rule in rules:
        severity = rule["severity"]
        spark_expression = rule["spark_exp"]
        error_message = rule["description"]

        error_columns.append(
            f.when(f.expr(f"NOT ({spark_expression})"), f.lit(error_message)).otherwise(f.lit(None))
        )
        severity_columns.append(
            f.when(f.expr(f"NOT ({spark_expression})"), f.lit(severity)).otherwise(f.lit(None))
        )

    return (
        df.withColumn("all_errors", f.array(*error_columns))
        .withColumn("all_sevchecks", f.array(*severity_columns))
        .withColumn("Reason", f.expr("filter(all_errors, x -> x is not null)"))
        .withColumn("DQ_severity", f.expr("filter(all_sevchecks, x -> x is not null)"))
        .drop("all_errors", "all_sevchecks")
    )


def cast_valid_records(df_valid, column_types):
    for column, target_type in column_types.items():
        if column not in df_valid.columns or not target_type:
            continue

        normalized_type = target_type.strip().lower()
        base_type = normalized_type.split("(")[0]

        if base_type == "date":
            df_valid = df_valid.withColumn(column, f.to_date(column, "yyyy-MM-dd"))
            continue

        cast_type = "string" if base_type in ["varchar", "char"] else target_type
        if cast_type.lower() != "string":
            df_valid = df_valid.withColumn(column, f.col(column).cast(cast_type))

    return df_valid.select(list(column_types.keys()))


def dq_rules(bucket, table, key):
    df = load_source_dataframe()
    column_types = load_glue_column_types(DATABASE, table)

    dtype_rules = build_dtype_rules(column_types)
    contract_rules = load_contract_rules(bucket, key)

    if len(contract_rules) == 0:
        return f"There are No Data quality rules for the {table}, Please Check!"

    all_rules = contract_rules + dtype_rules
    final_rules = [rule for rule in all_rules if keep_executable_rule(rule)]

    checked_df = apply_rules(df, final_rules)

    df_valid = checked_df.filter(f.size("Reason") == 0).drop("Reason", "DQ_severity")
    df_invalid = checked_df.filter(f.size("Reason") > 0)

    df_invalid = df_invalid.withColumn(
        "Reprocess_IND",
        f.when(f.array_contains(f.col("DQ_severity"), "ERROR"), f.lit("N")).otherwise(f.lit("Y")),
    )

    df_valid = cast_valid_records(df_valid, column_types)

    df_valid.write.format("parquet").mode("append").option("path", VALID_RECORDS_OUTPUT).insertInto(
        f"{DATABASE}.{table}"
    )
    df_invalid.write.format("parquet").option("path", INVALID_RECORDS_OUTPUT).mode("append").saveAsTable(
        f"{DATABASE}.{table}_error"
    )

    job.commit()


dq_rules(BUCKET, TABLE, CONTRACT_KEY)
