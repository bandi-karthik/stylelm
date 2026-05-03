def build_training_data(train_records, usr_feat, bus_feat, checkin_d,
                        tip_bus_d, tip_usr_d, photo_d, u_avg, b_avg, g_avg):
    features, labels = [], []
    for uid, bid, stars in train_records:
        fv = build_feature_vector(uid, bid, usr_feat, bus_feat, checkin_d,
                                  tip_bus_d, tip_usr_d, photo_d, u_avg, b_avg, g_avg)
        features.append(fv)
        labels.append(stars)
    return features, labels


def fit_xgboost(x_train, y_train):
    model = XGBRegressor(
        n_estimators=300, max_depth=6, learning_rate=0.08,
        subsample=0.8, colsample_bytree=0.8,
        reg_alpha=0.1, reg_lambda=1.0, seed=50
    )
    model.fit(x_train, y_train)
    return model


records = data_train.collect()
x_train, y_train = build_training_data(records, usr_features, bus_features, checkin_d,
                                        tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
model = fit_xgboost(x_train, y_train)
