def lambda_handler(event, context):
    print("DE_COPILOT_GEN_CONTRACTS Triggered!")

    target_db = event.get('database')
    target_table = event.get('table')

    if 'detail' in event:
        detail = event['detail']
        target_db = detail.get('databaseName', target_db)

        if 'changedTables' in detail:
            changed = detail.get('changedTables', [])
            if changed:
                target_table = changed[0]

        if 'tableName' in detail:
            target_table = detail.get('tableName', target_table)

    if not target_db or not target_table:
        print("No database or table provided")
        return {"statusCode": 400, "body": "No database or table provided"}

    ddl_obj, user_defined_pii = glue_metadata(target_db, target_table, region)
    if not ddl_obj:
        return {"statusCode": 400, "body": f"No DDL created for {target_db}.{target_table}"}

    if not user_defined_pii:
        user_defined_pii = default_pii

    schema = ddl_obj.get("schema", [])
    col_stats = get_athena_data(target_db, target_table, region, schema, user_defined_pii, athena_output)

    clean_stats = filter_pii(col_stats, user_defined_pii)

    row_count = clean_stats.get("ROW_COUNT", 0)
    column_stats = {k: v for k, v in clean_stats.items() if k != "ROW_COUNT"}

    ddl_obj["row_count"] = row_count
    ddl_obj["column_stats"] = column_stats

    print(f'Building the prompt! for {target_db}.{target_table}')
    payload = build_prompt(ddl_obj)
    print(f'Creating the Contracts for {target_db}.{target_table}')
    call_gemini(payload, target_table)
    print(f'Contracts created for {target_db}.{target_table} at s3://de-copilot-s3/contracts/{target_table}.json')
    return {
        "statusCode": 200,
        "body": f"Processed {target_db}.{target_table},Contracts stored at s3://de-copilot-s3/contracts/{target_table}.json "
    }
