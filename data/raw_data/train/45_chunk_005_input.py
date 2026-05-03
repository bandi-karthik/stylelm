def load_and_cache_train(spark_context, folder):
    train_path = os.path.join(folder, 'yelp_train.csv')
    rdd = spark_context.textFile(train_path)
    header = rdd.first()
    data = (rdd
            .filter(lambda row: row != header)
            .map(lambda row: row.split(','))
            .map(lambda cols: (cols[0], cols[1], float(cols[2]))))
    data.persist()
    return data


def build_lookup_dicts(train_rdd):
    user_to_bus = (train_rdd
                   .map(lambda x: (x[0], (x[1], x[2])))
                   .groupByKey()
                   .mapValues(lambda pairs: {b: r for b, r in pairs})
                   .collectAsMap())
    bus_to_user = (train_rdd
                   .map(lambda x: (x[1], (x[0], x[2])))
                   .groupByKey()
                   .mapValues(lambda pairs: {u: r for u, r in pairs})
                   .collectAsMap())
    return user_to_bus, bus_to_user


data_train = load_and_cache_train(spark_context, folder)
user_bus_dict, bus_user_dict = build_lookup_dicts(data_train)
