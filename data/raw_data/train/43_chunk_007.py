    test_rdd = sp.textFile(test)
    test_header = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_header).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()

    ans = []
    for i,j in test_pairs:
        predicted = rating(i,j,user_bus_dict, bus_user_dict, bus_user_unique, user_avg_dict, bus_avg_dict, global_ans_avg)
        ans.append((i,j,predicted))

    with open(output,'w') as f:
        f.write("user_id, business_id, prediction\n")
        for user_id, bus_id, pred in ans:
            f.write(f"{user_id},{bus_id},{pred}\n")
    end_time = time.time()
    print(f"Durantion: {end_time-start_time}")
    sp.stop()
