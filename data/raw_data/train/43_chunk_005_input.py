def load_train_ratings(spark_context, train_path):
    rdd = spark_context.textFile(train_path)
    header = rdd.first()
    return (rdd
            .filter(lambda row: row != header)
            .map(lambda row: row.split(','))
            .map(lambda cols: (cols[0], cols[1], float(cols[2]))))


def build_rating_dicts(train_rdd):
    user_business = (train_rdd
                     .map(lambda x: (x[0], (x[1], x[2])))
                     .groupByKey()
                     .mapValues(lambda pairs: {biz: rating for biz, rating in pairs})
                     .collectAsMap())
    business_user = (train_rdd
                     .map(lambda x: (x[1], (x[0], x[2])))
                     .groupByKey()
                     .mapValues(lambda pairs: {user: rating for user, rating in pairs})
                     .collectAsMap())
    return user_business, business_user


data_train = load_train_ratings(spark_context, train)
data_train.persist()
user_bus_dict, bus_user_dict = build_rating_dicts(data_train)
