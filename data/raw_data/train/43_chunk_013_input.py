def get_global_mean(train_rdd):
    total, count = (train_rdd
                    .map(lambda x: (x[2], 1))
                    .reduce(lambda a, b: (a[0] + b[0], a[1] + b[1])))
    return total / count


def get_test_pairs(spark_context, test_path):
    rdd = spark_context.textFile(test_path)
    header = rdd.first()
    return (rdd.filter(lambda r: r != header)
               .map(lambda r: r.split(','))
               .map(lambda c: (c[0], c[1]))
               .collect())


global_ans_avg = get_global_mean(data_train)
test_pairs = get_test_pairs(spark_context, test)
