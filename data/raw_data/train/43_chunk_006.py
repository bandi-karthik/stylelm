    user_avg_dict =  {}
    for i,j in user_bus_dict.items():
        vals = list(j.values())
        len_val = len(vals)
        user_avg_dict[i] = sum(vals)/len_val
    
    bus_avg_dict ={}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        len_val = len(vals)
        bus_avg_dict[i] = sum(vals)/len_val 
    
    bus_user_unique = {}
    for i,j in bus_user_dict.items():
        bus_user_unique[i]= set(j.keys())
    
    rating_1 = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b : (a[0]+b[0], a[1]+b[1]))
    global_ans_avg = rating_1[0]/rating_1[1]
