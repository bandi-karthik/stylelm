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
