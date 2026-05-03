def load_contract_rules(bucket, key):
    s3_client = boto3.client("s3")
    response = s3_client.get_object(Bucket=bucket, Key=key)
    contract = json.loads(response["Body"].read().decode("utf-8"))
    return contract.get("data_quality", {}).get("rules", [])


def select_executable_rules(rules):
    final_rules = []
    for rule in rules:
        column_name = rule.get("column", "")
        rule_type = rule.get("rule_type", "")
        spark_expression = rule.get("spark_exp")
        if not spark_expression:
            continue
        if column_name.upper() == "__TABLE__" or rule_type in {"pk", "fk"} or spark_expression.lower() == "true":
            continue
        final_rules.append(rule)
    return final_rules


def apply_data_quality_rules(data_frame, rules):
    error_columns = []
    severity_columns = []
    for rule in rules:
        spark_expression = rule["spark_exp"]
        message = rule["description"]
        severity = rule["severity"]
        failed_rule = functions.expr(f"NOT ({spark_expression})")
        error_columns.append(functions.when(failed_rule, functions.lit(message)).otherwise(functions.lit(None)))
        severity_columns.append(functions.when(failed_rule, functions.lit(severity)).otherwise(functions.lit(None)))

    return (
        data_frame.withColumn("all_errors", functions.array(*error_columns))
        .withColumn("all_sevchecks", functions.array(*severity_columns))
        .withColumn("Reason", functions.expr("filter(all_errors, x -> x is not null)"))
        .withColumn("DQ_severity", functions.expr("filter(all_sevchecks, x -> x is not null)"))
        .drop("all_errors", "all_sevchecks")
    )
