def build_stats_sql(database, table, schema, pii_list):
    pii_columns = {column.lower() for column in pii_list}
    select_statements = [
        f"""SELECT
        'ROW_COUNT' AS col_name,
        CAST(COUNT(*) AS VARCHAR) AS min_val,
        NULL AS max_val,
        NULL AS null_pct,
        NULL AS distinct_count
        FROM "{database}"."{table}"""
    ]

    for column in schema:
        column_name = column["name"]
        if column_name.lower() in pii_columns:
            continue
        select_statements.append(
            f"""SELECT
            '{column_name}' AS col_name,
            CAST(MIN("{column_name}") AS VARCHAR) AS min_val,
            CAST(MAX("{column_name}") AS VARCHAR) AS max_val,
            AVG(CASE WHEN "{column_name}" IS NULL THEN 1.0 ELSE 0 END) AS null_pct,
            APPROX_DISTINCT("{column_name}") AS distinct_count
            FROM "{database}"."{table}"""
        )
    return "\nUNION ALL\n".join(statement.strip() for statement in select_statements) if select_statements else None


def athena_setup(database, region, query, athena_output):
    try:
        response = athena_client.start_query_execution(
            QueryString=query,
            QueryExecutionContext={"Database": database},
            ResultConfiguration={"OutputLocation": athena_output},
        )
        query_id = response["QueryExecutionId"]
        while True:
            execution = athena_client.get_query_execution(QueryExecutionId=query_id)
            status = execution["QueryExecution"]["Status"]["State"]
            if status == "SUCCEEDED":
                break
            if status in {"FAILED", "CANCELLED"}:
                reason = execution["QueryExecution"]["Status"].get("StateChangeReason", "Unknown")
                raise RuntimeError(f"Query Failed: {reason}")
            time.sleep(5)
        return athena_client.get_query_results(QueryExecutionId=query_id)
    except Exception as exc:
        print("error in run_athena_query:", str(exc))
        return None
