    train_user_avg = data_train.map(lambda x: (x[0],(x[2],1))).reduceByKey(lambda a,b: (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()
    train_bus_avg = data_train.map(lambda x: (x[1], (x[2],1))).reduceByKey(lambda a,b : (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()

    rat_stats = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b: (a[0]+b[0], a[1]+b[1]))
    g_avg = rat_stats[0] / rat_stats[1]
