def get_athena_data(database, table, region, schema, pii_list, athena_output):
    try:
        sql = build_stats_sql(database, table, schema, pii_list)

        if not sql:
            print("no non-PII columns found for stats")
            return {}

        query_out = athena_setup(database, region, sql, athena_output)

        if not query_out:
            return {}

        rows = query_out["ResultSet"]["Rows"]
        col_stats = parse_stats_rows(rows)


        return col_stats

    except Exception as e:
        print("error in get_athena_data:", str(e))
        return {}

def parse_stats_rows(rows):
    data_rows = rows[1:]

    stats = {'ROW_COUNT' : 0}

    for r in data_rows:
        vals = [c.get("VarCharValue") for c in r["Data"]]


        col_name = vals[0]
        min_val = vals[1]
        if col_name == 'ROW_COUNT':
            stats['ROW_COUNT'] = min_val if min_val else 0
            continue

        max_val = vals[2]
        null_pct = vals[3]
        distinct = vals[4]

        try:
            null_pct = float(null_pct) if null_pct is not None else None
        except:
            pass

        try:
            distinct = int(distinct) if distinct is not None else None
        except:
            pass

        stats[col_name] = {
            "min": min_val,
            "max": max_val,
            "null_pct": null_pct,
            "distinct_count": distinct
        }

    return stats

    

# remove the pii information in the column stats from athena
def filter_pii(col_stats, pii_list):
    pii_columns = set(c.lower() for c in pii_list)

    cleaned_stats = {}
    for col_name, vals in col_stats.items():
        if col_name.lower() not in pii_columns:
            cleaned_stats[col_name] = vals

    return cleaned_stats
