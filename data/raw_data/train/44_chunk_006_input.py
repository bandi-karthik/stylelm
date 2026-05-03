def build_feature_matrix(pairs, usr_feat, bus_feat, checkin_d, tip_bus_d, tip_usr_d,
                         photo_d, train_u_avg, train_b_avg, g_avg):
    return [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d, tip_bus_d,
                                 tip_usr_d, photo_d, train_u_avg, train_b_avg, g_avg)
            for u, b, *_ in pairs]


def train_xgb_model(x_train, y_train):
    model = XGBRegressor(
        n_estimators=300, max_depth=6, learning_rate=0.08,
        subsample=0.8, colsample_bytree=0.8,
        reg_alpha=0.1, reg_lambda=1.0, seed=50
    )
    model.fit(x_train, y_train)
    return model


train_records = data_train.collect()
x_train = build_feature_matrix(train_records, usr_features, bus_features, checkin_d,
                                tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
y_train = [stars for _, _, stars in train_records]
model = train_xgb_model(x_train, y_train)

test_pairs = (spark_context.textFile(test_file)
              .filter(lambda row: row != spark_context.textFile(test_file).first())
              .map(lambda row: row.split(','))
              .map(lambda cols: (cols[0], cols[1]))
              .collect())

x_test = [build_feature_vector(u, b, usr_features, bus_features, checkin_d,
                               tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
          for u, b in test_pairs]
predicted = model.predict(x_test)
