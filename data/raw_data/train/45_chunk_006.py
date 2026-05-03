    user_avg_dict = {}
    for i,j in user_bus_dict.items():
        vals = list(j.values())
        user_avg_dict[i] = sum(vals)/ len(vals)
    
    bus_avg_dict = {}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        bus_avg_dict[i] = sum(vals)/ len(vals)
    
    bus_user_unique = {}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        bus_user_unique[i] = sum(vals)/len(vals)

    rat_stats = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b: (a[0]+b[0], a[1]+b[1]))
    #global average 
    g_avg = rat_stats[0]/rat_stats[1]
