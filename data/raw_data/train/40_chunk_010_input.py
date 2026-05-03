def create_basket_rdd(spark_context, input_file, case):
    raw = spark_context.textFile(input_file)
    header = raw.first()
    data = raw.filter(lambda row: row != header).map(lambda row: row.split(','))
    if case == 1:
        keyed = data.map(lambda cols: (cols[0].strip(), cols[1].strip()))
    else:
        keyed = data.map(lambda cols: (cols[1].strip(), cols[0].strip()))
    baskets = keyed.groupByKey().map(lambda x: list(set(x[1])))
    baskets.persist()
    return baskets, baskets.count()


spark_context = SparkContext(appName='task1')
basket_rdd, total_bask = create_basket_rdd(spark_context, input_file, starter)
