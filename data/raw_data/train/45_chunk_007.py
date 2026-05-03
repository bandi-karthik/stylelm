    # xgboost model trainng
    train_collected = data_train.collect()

    x_train = []
    y_train = []

    for i,j, stars in train_collected:
        fv = makefv(i,j, usr_feat, bus_feat, checkin_d, g_avg)
        x_train.append(fv)
        y_train.append(stars)
        

    model = XGBRegressor(n_estimators = 100, max_depth=7, learning_rate =0.1, seed=50)
    model.fit(x_train, y_train)
