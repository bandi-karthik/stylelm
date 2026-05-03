def pearson_sim(rating1, rating2, co_users, avg1, avg2):
    n = len(co_users)
    if n<2:
        return 0.0
    num=0.0
    denom1 = 0.0
    denom2 = 0.0
    for i in co_users:
        diff1 = rating1[i] - avg1 
        diff2 = rating2[i] - avg2 
        num = num + (diff1*diff2)
        denom1 = denom1 + (diff1*diff1)
        denom2 = denom2 + (diff2*diff2)
    if denom1 ==0 or denom2 == 0:
        return 0.0 
    new_denom = (denom1**0.5)*(denom2**0.5)
    return num/new_denom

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
