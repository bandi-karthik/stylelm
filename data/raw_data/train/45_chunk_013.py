if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]

    sp = SparkContext(appName='task2_3')
    sp.setLogLevel('ERROR')

    train_path = os.path.join(folder, 'yelp_train.csv')
    train_rdd = sp.textFile(train_path)
    train_head = train_rdd.first()

    data_train = train_rdd.filter(lambda x:x!=train_head).map(lambda x:x.split(',')).map(lambda x:(x[0], x[1] ,float(x[2])))

    # chachig the data so it wont consume time to reload 
    data_train.persist()

    user_bus_dict = data_train.map(lambda x:(x[0], (x[1], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()
    bus_user_dict = data_train.map(lambda x: (x[1], (x[0], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()
