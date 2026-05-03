    rating_1 = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b : (a[0]+b[0], a[1]+b[1]))
    global_ans_avg = rating_1[0]/rating_1[1]

    test_rdd = sp.textFile(test)
    test_header = test_rdd.first()
    test_pairs = test_rdd.filter(lambda x:x!=test_header).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()
