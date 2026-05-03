def detect_and_parse(rdd, header):
    n_cols = len(header.strip().split(","))
    parser = parse_raw_tafeng_row if n_cols > 2 else parse_preprocessed_row
    return rdd.filter(lambda row: row != header).map(parser)


def build_filtered_baskets(data_rdd, min_size):
    return (data_rdd
            .groupByKey()
            .map(lambda x: list(set(x[1])))
            .filter(lambda basket: len(basket) > min_size))


if __name__ == "__main__":
    start_time = time.time()

    filter_thresh = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]

    spark_context = SparkContext(appName='task2')
    spark_context.setLogLevel("ERROR")

    raw_rdd = spark_context.textFile(input_file)
    header = raw_rdd.first()

    data = detect_and_parse(raw_rdd, header)
    basket_rdd = build_filtered_baskets(data, filter_thresh)
    basket_rdd.persist()
    total_bask = basket_rdd.count()
