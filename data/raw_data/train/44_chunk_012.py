    test_rdd = sp.textFile(test_file)
    test_head = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()

    x_test = []
    for i,j in test_pairs:
        fv = makefv(i, j, usr_features, bus_features, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
        x_test.append(fv)
    
    predicted = model.predict(x_test)

    # saving the file 
    with open(out_file, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for i in range(len(test_pairs)):
            pred = max(1.0, min(5.0, float(predicted[i])))
            f.write(f"{test_pairs[i][0]},{test_pairs[i][1]},{pred}\n")
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop()
