    train_collected = data_train.collect()

    x_train = []
    y_train = []

    for i,j, stars in train_collected:
        fv = makefv(i,j,usr_features, bus_features, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
        x_train.append(fv)
        y_train.append(stars)

    model = XGBRegressor(n_estimators = 300, max_epth = 6, learning_rate = 0.08, subsample = 0.8, colsample_bytree=0.8, reg_alpha=0.1,
                         reg_lambda = 1.0, seed=50)
    model.fit(x_train,y_train)

    test_rdd = sp.textFile(test_file)
    test_head = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()

    x_test = []
    for i,j in test_pairs:
        fv = makefv(i, j, usr_features, bus_features, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
        x_test.append(fv)
    
    predicted = model.predict(x_test)
