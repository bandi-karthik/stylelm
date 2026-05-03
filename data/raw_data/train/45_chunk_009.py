    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x: (x[0], x[1])).collect()

    # prediftion using the trained model 
    x_test = []
    for i,j in test_pairs:
        fv = makefv(i,j,usr_feat, bus_feat, checkin_d, g_avg)
        x_test.append(fv)
    
    model_preds = model.predict(x_test)
