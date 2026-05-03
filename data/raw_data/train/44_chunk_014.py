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
