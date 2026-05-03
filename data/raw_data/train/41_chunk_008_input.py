def initialize_spark_and_load(input_file):
    spark_context = SparkContext(appName='task2')
    spark_context.setLogLevel("ERROR")
    rdd = spark_context.textFile(input_file)
    header = rdd.first()
    n_cols = len(header.strip().split(","))
    parser = parse_raw_tafeng_row if n_cols > 2 else parse_preprocessed_row
    data = rdd.filter(lambda row: row != header).map(parser)
    return spark_context, data


if __name__ == "__main__":
    start_time = time.time()
    filter_thresh = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]
    spark_context, data = initialize_spark_and_load(input_file)
