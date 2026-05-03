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
