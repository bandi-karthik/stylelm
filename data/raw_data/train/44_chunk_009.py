if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]

    sp = SparkContext(appName='task2_2')
    sp.setLogLevel('ERROR')

    train_path = os.path.join(folder, 'yelp_train.csv')
    train_rdd = sp.textFile(train_path)
    train_head = train_rdd.first()

    data_train = train_rdd.filter(lambda x:x!=train_head).map(lambda x:x.split(',')).map(lambda x: (x[0],x[1],float(x[2])))

    # cahing the data so it wont reload everytime 
    data_train.persist()

    train_user_avg = data_train.map(lambda x: (x[0],(x[2],1))).reduceByKey(lambda a,b: (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()
    train_bus_avg = data_train.map(lambda x: (x[1], (x[2],1))).reduceByKey(lambda a,b : (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()

    rat_stats = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b: (a[0]+b[0], a[1]+b[1]))
    g_avg = rat_stats[0] / rat_stats[1]
