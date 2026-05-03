def parse_tafeng_row(line):
    cols = [c.strip().strip('"') for c in line.split(",")]
    date = normalize_date_to_short(cols[0])
    key = f"{date}-{cols[1]}"
    try:
        prod = str(int(float(cols[5])))
    except ValueError:
        prod = cols[5]
    return key, prod


def load_baskets_from_csv(spark_context, input_file, filter_thresh):
    rdd = spark_context.textFile(input_file)
    header = rdd.first()
    n_cols = len(header.strip().split(","))
    parser = parse_tafeng_row if n_cols > 2 else parse_preprocessed_row
    data = rdd.filter(lambda row: row != header).map(parser)
    baskets = (data
               .groupByKey()
               .map(lambda x: list(set(x[1])))
               .filter(lambda b: len(b) > filter_thresh))
    baskets.persist()
    return baskets, baskets.count()


basket_rdd, total_bask = load_baskets_from_csv(spark_context, input_file, filter_thresh)
