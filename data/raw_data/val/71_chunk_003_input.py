def parse_stats_rows(rows):
    stats = {"ROW_COUNT": 0}
    for row in rows[1:]:
        values = [cell.get("VarCharValue") for cell in row["Data"]]
        column_name, min_value = values[0], values[1]
        if column_name == "ROW_COUNT":
            stats["ROW_COUNT"] = min_value if min_value else 0
            continue
        null_percent = values[3]
        distinct_count = values[4]
        try:
            null_percent = float(null_percent) if null_percent is not None else None
        except Exception:
            pass
        try:
            distinct_count = int(distinct_count) if distinct_count is not None else None
        except Exception:
            pass
        stats[column_name] = {
            "min": min_value,
            "max": values[2],
            "null_pct": null_percent,
            "distinct_count": distinct_count,
        }
    return stats


def get_athena_data(database, table, region, schema, pii_list, athena_output):
    try:
        sql = build_stats_sql(database, table, schema, pii_list)
        if not sql:
            print("no non-PII columns found for stats")
            return {}
        query_result = athena_setup(database, region, sql, athena_output)
        if not query_result:
            return {}
        return parse_stats_rows(query_result["ResultSet"]["Rows"])
    except Exception as exc:
        print("error in get_athena_data:", str(exc))
        return {}


def filter_pii(col_stats, pii_list):
    pii_columns = {column.lower() for column in pii_list}
    return {name: value for name, value in col_stats.items() if name.lower() not in pii_columns}
