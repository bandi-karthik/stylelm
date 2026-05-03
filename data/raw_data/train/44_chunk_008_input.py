def compute_entity_averages(train_rdd, key_index):
    return (train_rdd
            .map(lambda x: (x[key_index], (x[2], 1)))
            .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
            .mapValues(lambda x: x[0] / x[1])
            .collectAsMap())


def compute_global_avg(train_rdd):
    total, count = train_rdd.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return total / count


train_user_avg = compute_entity_averages(data_train, key_index=0)
train_bus_avg = compute_entity_averages(data_train, key_index=1)
g_avg = compute_global_avg(data_train)
