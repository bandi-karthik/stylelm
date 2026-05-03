    user_bus_dict = data_train.map(lambda x: (x[0], (x[1], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()
    bus_user_dict = data_train.map(lambda x: (x[1], (x[0],x[2]))).groupByKey().mapValues(lambda x: {i: j for i,j in x}).collectAsMap()

    bus_user_unique = {}
    for i,j in bus_user_dict.items():
        bus_user_unique[i]= set(j.keys())
