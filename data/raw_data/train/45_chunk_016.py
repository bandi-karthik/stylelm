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

    test_rdd = sp.textFile(test_file)
    test_head = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x: (x[0], x[1])).collect()
