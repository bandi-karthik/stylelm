def setup_training_pipeline(spark_context, folder):
    train_path = os.path.join(folder, 'yelp_train.csv')
    rdd = spark_context.textFile(train_path)
    header = rdd.first()
    data = (rdd
            .filter(lambda row: row != header)
            .map(lambda row: row.split(','))
            .map(lambda cols: (cols[0], cols[1], float(cols[2]))))
    data.persist()

    user_avgs = (data
                 .map(lambda x: (x[0], (x[2], 1)))
                 .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
                 .mapValues(lambda x: x[0] / x[1])
                 .collectAsMap())
    bus_avgs = (data
                .map(lambda x: (x[1], (x[2], 1)))
                .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
                .mapValues(lambda x: x[0] / x[1])
                .collectAsMap())
    total, count = data.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return data, user_avgs, bus_avgs, total / count


if __name__ == "__main__":
    start_time = time.time()
    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]

    spark_context = SparkContext(appName='task2_2')
    spark_context.setLogLevel('ERROR')
    data_train, train_user_avg, train_bus_avg, g_avg = setup_training_pipeline(spark_context, folder)
