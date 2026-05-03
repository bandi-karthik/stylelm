def resolve_target_table(event):
    target_database = event.get("database")
    target_table = event.get("table")
    detail = event.get("detail", {})
    if detail:
        target_database = detail.get("databaseName", target_database)
        changed_tables = detail.get("changedTables", [])
        if changed_tables:
            target_table = changed_tables[0]
        target_table = detail.get("tableName", target_table)
    return target_database, target_table


def lambda_handler(event, context):
    print("DE_COPILOT_GEN_CONTRACTS Triggered!")
    target_database, target_table = resolve_target_table(event)
    if not target_database or not target_table:
        print("No database or table provided")
        return {"statusCode": 400, "body": "No database or table provided"}

    ddl_object, user_defined_pii = glue_metadata(target_database, target_table, REGION)
    if not ddl_object:
        return {"statusCode": 400, "body": f"No DDL created for {target_database}.{target_table}"}

    pii_columns = user_defined_pii or DEFAULT_PII_COLUMNS
    schema = ddl_object.get("schema", [])
    column_stats = get_athena_data(target_database, target_table, REGION, schema, pii_columns, ATHENA_OUTPUT)
    clean_stats = filter_pii(column_stats, pii_columns)

    ddl_object["row_count"] = clean_stats.get("ROW_COUNT", 0)
    ddl_object["column_stats"] = {key: value for key, value in clean_stats.items() if key != "ROW_COUNT"}
    print(f"Building the prompt! for {target_database}.{target_table}")
    payload = build_prompt(ddl_object)
    print(f"Creating the Contracts for {target_database}.{target_table}")
    call_gemini(payload, target_table)
    print(f"Contracts created for {target_database}.{target_table} at s3://de-copilot-s3/contracts/{target_table}.json")
    return {
        "statusCode": 200,
        "body": f"Processed {target_database}.{target_table},Contracts stored at s3://de-copilot-s3/contracts/{target_table}.json ",
    }
