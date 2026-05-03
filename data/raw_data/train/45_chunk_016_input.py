def train_xgboost(records, usr_feat, bus_feat, checkin_d, g_avg):
    x = [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d, g_avg) for u, b, _ in records]
    y = [s for _, _, s in records]
    model = XGBRegressor(n_estimators=100, max_depth=7, learning_rate=0.1, seed=50)
    model.fit(x, y)
    return model


def collect_test_pairs(spark_context, test_path):
    rdd = spark_context.textFile(test_path)
    header = rdd.first()
    return (rdd.filter(lambda r: r != header)
               .map(lambda r: r.split(','))
               .map(lambda c: (c[0], c[1]))
               .collect())


model = train_xgboost(data_train.collect(), usr_feat, bus_feat, checkin_d, g_avg)
test_pairs = collect_test_pairs(spark_context, test_file)
