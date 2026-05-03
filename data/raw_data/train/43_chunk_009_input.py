def load_cf_training_data(spark_context, train_path):
    rdd = spark_context.textFile(train_path)
    header = rdd.first()
    data = (rdd
            .filter(lambda r: r != header)
            .map(lambda r: r.split(','))
            .map(lambda c: (c[0], c[1], float(c[2]))))
    data.persist()

    user_bus = (data.map(lambda x: (x[0], (x[1], x[2])))
                .groupByKey()
                .mapValues(lambda pairs: {b: r for b, r in pairs})
                .collectAsMap())
    bus_user = (data.map(lambda x: (x[1], (x[0], x[2])))
                .groupByKey()
                .mapValues(lambda pairs: {u: r for u, r in pairs})
                .collectAsMap())

    user_avg = {uid: sum(ratings.values()) / len(ratings) for uid, ratings in user_bus.items()}
    bus_avg = {bid: sum(ratings.values()) / len(ratings) for bid, ratings in bus_user.items()}
    bus_unique = {bid: set(users.keys()) for bid, users in bus_user.items()}
    total, count = data.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))

    return data, user_bus, bus_user, user_avg, bus_avg, bus_unique, total / count


data_train, user_bus_dict, bus_user_dict, user_avg_dict, bus_avg_dict, bus_user_unique, global_ans_avg = load_cf_training_data(spark_context, train)
