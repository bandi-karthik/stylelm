def rating(user_id, business_id, user_bus, bus_user, bus_user_unique, user_avg, bus_avg, ans_avg): # will use this to predict the rating for a user and business pair 
    
    user_exists = user_id in user_bus 
    bus_exists = business_id in bus_user
    
    b_u = user_avg.get(user_id, ans_avg)
    b_i = bus_avg.get(business_id, ans_avg)
    base = b_u + b_i - ans_avg
    


    if not user_exists and not bus_exists:
        return base # if nothing is there , just returning the last answer 
    
    if not user_exists:
        return b_i
    if not bus_exists:
        return b_u
