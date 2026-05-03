def train_model(train_records, usr_feat, bus_feat, checkin_d, g_avg):
    x_train = [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d, g_avg)
               for u, b, _ in train_records]
    y_train = [stars for _, _, stars in train_records]
    model = XGBRegressor(n_estimators=100, max_depth=7, learning_rate=0.1, seed=50)
    model.fit(x_train, y_train)
    return model


train_collected = data_train.collect()
model = train_model(train_collected, usr_feat, bus_feat, checkin_d, g_avg)
