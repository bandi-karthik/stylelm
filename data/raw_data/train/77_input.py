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


def get_glue_metadata(database, table):
    try:
        response = glue_client.get_table(DatabaseName=database, Name=table)
        table_info = response["Table"]

        schema = []
        pii_columns = []

        for column in table_info["StorageDescriptor"]["Columns"]:
            comment = column.get("Comment", "").lower()
            is_primary_key = "pk" in comment or "primary_key" in comment
            is_foreign_key = "fk" in comment or "foreign_key" in comment

            if "pii_column" in comment:
                pii_columns.append(column["Name"])

            schema.append(
                {
                    "name": column["Name"],
                    "type": column["Type"],
                    "nullable": not is_primary_key,
                    "partition_key": False,
                    "primary_key": is_primary_key,
                    "foreign_key": is_foreign_key,
                    "comments": column.get("Comment", ""),
                }
            )

        for column in table_info.get("PartitionKeys", []):
            schema.append(
                {
                    "name": column["Name"],
                    "type": column["Type"],
                    "nullable": True,
                    "partition_key": True,
                    "primary_key": False,
                    "foreign_key": False,
                    "comments": column.get("Comment", ""),
                }
            )

        ddl_object = {
            "table_name": table_info["Name"],
            "database": table_info["DatabaseName"],
            "schema": schema,
        }
        return ddl_object, pii_columns

    except Exception as exc:
        print("error in glue_metadata:", str(exc))
        return {}, []


def build_column_stats_query(database, table, schema, pii_columns):
    pii_set = {column.lower() for column in pii_columns}

    selects = [
        f"""
        SELECT
            'ROW_COUNT' AS col_name,
            CAST(COUNT(*) AS VARCHAR) AS min_val,
            NULL AS max_val,
            NULL AS null_pct,
            NULL AS distinct_count
        FROM "{database}"."{table}"
        """.strip()
    ]

    for column in schema:
        column_name = column["name"]
        if column_name.lower() in pii_set:
            continue

        selects.append(
            f"""
            SELECT
                '{column_name}' AS col_name,
                CAST(MIN("{column_name}") AS VARCHAR) AS min_val,
                CAST(MAX("{column_name}") AS VARCHAR) AS max_val,
                AVG(CASE WHEN "{column_name}" IS NULL THEN 1.0 ELSE 0 END) AS null_pct,
                APPROX_DISTINCT("{column_name}") AS distinct_count
            FROM "{database}"."{table}"
            """.strip()
        )

    return "\nUNION ALL\n".join(selects) if selects else None


def run_athena_query(database, query):
    response = athena_client.start_query_execution(
        QueryString=query,
        QueryExecutionContext={"Database": database},
        ResultConfiguration={"OutputLocation": ATHENA_OUTPUT},
    )
    query_id = response["QueryExecutionId"]

    while True:
        status_response = athena_client.get_query_execution(QueryExecutionId=query_id)
        status = status_response["QueryExecution"]["Status"]["State"]

        if status == "SUCCEEDED":
            break
        if status in ("FAILED", "CANCELLED"):
            reason = status_response["QueryExecution"]["Status"].get("StateChangeReason", "Unknown")
            raise RuntimeError(f"Query Failed: {reason}")

        time.sleep(5)

    return athena_client.get_query_results(QueryExecutionId=query_id)


def parse_stats_rows(rows):
    stats = {"ROW_COUNT": 0}

    for row in rows[1:]:
        values = [cell.get("VarCharValue") for cell in row["Data"]]
        column_name = values[0]

        if column_name == "ROW_COUNT":
            stats["ROW_COUNT"] = values[1] if values[1] else 0
            continue

        null_pct = values[3]
        distinct_count = values[4]

        try:
            null_pct = float(null_pct) if null_pct is not None else None
        except Exception:
            pass

        try:
            distinct_count = int(distinct_count) if distinct_count is not None else None
        except Exception:
            pass

        stats[column_name] = {
            "min": values[1],
            "max": values[2],
            "null_pct": null_pct,
            "distinct_count": distinct_count,
        }

    return stats


def get_athena_column_stats(database, table, schema, pii_columns):
    try:
        query = build_column_stats_query(database, table, schema, pii_columns)
        if not query:
            print("no non-PII columns found for stats")
            return {}

        result = run_athena_query(database, query)
        return parse_stats_rows(result["ResultSet"]["Rows"])

    except Exception as exc:
        print("error in get_athena_data:", str(exc))
        return {}


def remove_pii_stats(column_stats, pii_columns):
    pii_set = {column.lower() for column in pii_columns}
    return {
        column_name: values
        for column_name, values in column_stats.items()
        if column_name.lower() not in pii_set
    }


def build_prompt(ddl_object):
    response = s3_client.get_object(Bucket=S3_BUCKET, Key="prompt/llm_prompt.txt")
    template = response["Body"].read().decode("utf-8")
    return template.replace("{ddl_obj}", json.dumps(ddl_object, indent=2))


def call_gemini(prompt, table):
    try:
        api_key = os.environ["GEMINI_API_KEY"]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent?key={api_key}"

        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        response = http.request(
            "POST",
            url,
            body=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )

        response_json = json.loads(response.data.decode("utf-8"))
        text = response_json["candidates"][0]["content"]["parts"][0]["text"]
        clean_json_text = re.sub(r"```json\n?|```", "", text).strip()
        contract = json.loads(clean_json_text)

        s3_client.put_object(
            Bucket=S3_BUCKET,
            Key=f"contracts/{table}.json",
            Body=json.dumps(contract, indent=2),
            ContentType="application/json",
        )

    except Exception as exc:
        print("error in call_gemini:", str(exc))


def resolve_target_table(event):
    target_db = event.get("database")
    target_table = event.get("table")

    detail = event.get("detail", {})
    if detail:
        target_db = detail.get("databaseName", target_db)

        changed_tables = detail.get("changedTables", [])
        if changed_tables:
            target_table = changed_tables[0]

        target_table = detail.get("tableName", target_table)

    return target_db, target_table


def lambda_handler(event, context):
    print("DE_COPILOT_GEN_CONTRACTS Triggered!")

    target_db, target_table = resolve_target_table(event)
    if not target_db or not target_table:
        print("No database or table provided")
        return {"statusCode": 400, "body": "No database or table provided"}

    ddl_object, user_defined_pii = get_glue_metadata(target_db, target_table)
    if not ddl_object:
        return {"statusCode": 400, "body": f"No DDL created for {target_db}.{target_table}"}

    pii_columns = user_defined_pii or DEFAULT_PII_COLUMNS
    schema = ddl_object.get("schema", [])

    column_stats = get_athena_column_stats(target_db, target_table, schema, pii_columns)
    clean_stats = remove_pii_stats(column_stats, pii_columns)

    ddl_object["row_count"] = clean_stats.get("ROW_COUNT", 0)
    ddl_object["column_stats"] = {
        column: values for column, values in clean_stats.items()
        if column != "ROW_COUNT"
    }

    print(f"Building the prompt! for {target_db}.{target_table}")
    prompt = build_prompt(ddl_object)

    print(f"Creating the Contracts for {target_db}.{target_table}")
    call_gemini(prompt, target_table)

    output_path = f"s3://{S3_BUCKET}/contracts/{target_table}.json"
    print(f"Contracts created for {target_db}.{target_table} at {output_path}")

    return {
        "statusCode": 200,
        "body": f"Processed {target_db}.{target_table},Contracts stored at {output_path} ",
    }
