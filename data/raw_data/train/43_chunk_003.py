    user_rated_business = user_bus[user_id]
    target_business = bus_user_unique[business_id]

    # will append the sim, rating 
    same = []
    target_biz_avg = bus_avg.get(business_id, ans_avg)
    
    for i,r in user_rated_business.items():
        if i==business_id:
            continue 
        
        if i not in bus_user_unique:
            continue
        
        co_users = target_business & bus_user_unique[i]
        
        if len(co_users)<2:
            neigh_avg = bus_avg.get(i,ans_avg)
            if neigh_avg!=0:
                sim = float(target_biz_avg/neigh_avg)
                
                if 0<sim and sim<1:
                    same.append((sim,r))
            continue
            
        avg1 = target_biz_avg
        avg2 = bus_avg.get(i,ans_avg)
        
        sim = pearson_sim(bus_user[business_id], bus_user[i], co_users, avg1, avg2)
        
        if 0<sim<1:
            same.append((sim,r))
        elif sim>=1:
            same.append((1.0/sim,r))
