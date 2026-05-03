def cf_rating(user_id, business_id, user_bus,bus_user, bus_user_unique, user_avg, bus_avg, ans_avg):
    user_exists = user_id in user_bus 
    bus_exists = business_id in bus_user 

    b_u = user_avg.get(user_id, ans_avg)
    b_i = bus_avg.get(business_id, ans_avg)
    base = b_u + b_i - ans_avg 

    if not user_exists and not bus_exists:
        return base, 0 
    
    if not user_exists:
        return b_i, 0 
    if not bus_exists:
        return b_u, 0 
    
    user_rated_business = user_bus[user_id]
    target_business = bus_user_unique[business_id]

    same=[]
    target_bus_avg = bus_avg.get(business_id, ans_avg)

    for i,r in user_rated_business.items():
        if i==business_id:
            continue  

        if i not in bus_user_unique:
            continue

        co_users = target_business & bus_user_unique[i]

        if len(co_users)<2:
            neigh_avg = bus_avg.get(i,ans_avg)
            if neigh_avg !=0:
                sim = float(target_bus_avg/ neigh_avg)
                if 0<sim and sim<1:
                    same.append((sim,r))
            continue

        avg1 = target_bus_avg
        avg2 = bus_avg.get(i, ans_avg)

        sim = pearson_sim(bus_user[business_id], bus_user[i], co_users, avg1, avg2)

        if  0<sim<1:
            same.append((sim,r))
        elif sim>=1:
            same.append((1.0/sim, r))
    
    if not same:
        return base,0
    
    same.sort(key = lambda x:-x[0])
    top = same[:30] # slicing the first 30 elemnts 

    w_sum = 0.0
    w_tot = 0.0

    for i,j in top:
        w_sum = w_sum + (i*j)
        w_tot = w_tot + abs(i)
    
    if w_tot ==0:
        return base,0 
    
    final_ans = w_sum/w_tot 
    return max(1.0, min(5.0, final_ans)), len(top)
