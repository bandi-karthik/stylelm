def init_spark_and_load_train(folder):
    spark_context = SparkContext(appName='task2_3')
    spark_context.setLogLevel('ERROR')
    train_path = os.path.join(folder, 'yelp_train.csv')
    rdd = spark_context.textFile(train_path)
    header = rdd.first()
    data = (rdd.filter(lambda r: r != header)
               .map(lambda r: r.split(','))
               .map(lambda c: (c[0], c[1], float(c[2]))))
    data.persist()
    user_bus = (data.map(lambda x: (x[0], (x[1], x[2])))
                .groupByKey().mapValues(lambda p: {b: r for b, r in p}).collectAsMap())
    bus_user = (data.map(lambda x: (x[1], (x[0], x[2])))
                .groupByKey().mapValues(lambda p: {u: r for u, r in p}).collectAsMap())
    return spark_context, data, user_bus, bus_user


if __name__ == "__main__":
    start_time = time.time()
    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]
    spark_context, data_train, user_bus_dict, bus_user_dict = init_spark_and_load_train(folder)
