def cast_valid_records(data_frame, dtype_map):
    for column_name, target_type in dtype_map.items():
        if column_name not in data_frame.columns or not target_type:
            continue
        base_type = target_type.strip().lower().split("(")[0]
        if base_type == "date":
            data_frame = data_frame.withColumn(column_name, functions.to_date(column_name, "yyyy-MM-dd"))
        elif base_type not in {"string", "varchar", "char"}:
            data_frame = data_frame.withColumn(column_name, functions.col(column_name).cast(target_type))
    return data_frame.select(list(dtype_map.keys()))


def dq_rules(bucket, table, key):
    incoming_frame = spark.read.option("header", "true").option("inferschema", "false").csv(INPUT_PATH)
    dtype_map = load_table_dtypes(DATABASE, table)
    contract_rules = load_contract_rules(bucket, key)
    if not contract_rules:
        return f"There are No Data quality rules for the {table}, Please Check!"

    all_rules = contract_rules + build_dtype_rules(dtype_map)
    executable_rules = select_executable_rules(all_rules)
    checked_frame = apply_data_quality_rules(incoming_frame, executable_rules)
    valid_frame = checked_frame.filter(functions.size("Reason") == 0).drop("Reason", "DQ_severity")
    invalid_frame = checked_frame.filter(functions.size("Reason") > 0)
    invalid_frame = invalid_frame.withColumn(
        "Reprocess_IND",
        functions.when(functions.array_contains(functions.col("DQ_severity"), "ERROR"), functions.lit("N")).otherwise(functions.lit("Y")),
    )
    valid_frame = cast_valid_records(valid_frame, dtype_map)
    valid_frame.write.format("parquet").mode("append").option("path", VALID_RECORDS_OUTPUT).insertInto(f"{DATABASE}.{table}")
    invalid_frame.write.format("parquet").option("path", INVALID_RECORDS_OUTPUT).mode("append").saveAsTable(f"{DATABASE}.{table}_error")
    job.commit()


dq_rules(CONTRACT_BUCKET, TABLE_NAME, CONTRACT_KEY)
