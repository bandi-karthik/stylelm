def build_baskets(data_rdd, case):
    if case == 1:
        key_fn = lambda row: (row[0].strip(), row[1].strip())
    else:
        key_fn = lambda row: (row[1].strip(), row[0].strip())
    return (data_rdd
            .map(key_fn)
            .groupByKey()
            .map(lambda x: list(set(x[1]))))


if __name__ == "__main__":
    start_time = time.time()

    case = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]

    spark_context = SparkContext(appName='task1')

    raw_rdd = spark_context.textFile(input_file)
    header = raw_rdd.first()
    data = raw_rdd.filter(lambda row: row != header).map(lambda row: row.split(","))

    basket_rdd = build_baskets(data, case)
    basket_rdd.persist()
    total_baskets = basket_rdd.count()
