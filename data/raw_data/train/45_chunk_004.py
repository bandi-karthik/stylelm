def makefv(user_id, bus_id, usr_feat, bus_feat, checkin_d, g_avg):

    # am using the same features i used for the task2_2

    uf = usr_feat.get(user_id, {})
    bf = bus_feat.get(bus_id, {})

    bus_stars = bf.get('bus_stars', g_avg)
    if bus_stars is None:
        bus_stars = g_avg
    
    bus_rev_cnt = bf.get('bus_review_cnt', 0)
    bus_price = bf.get('bus_price_range',0)
    if bus_price is None:
        bus_price =0
    
    user_reviewcnt = uf.get('user_review_cnt',0)
    user_use = uf.get('user_use',0)
    user_fans = uf.get('user_fans',0)
    user_avg = uf.get('user_avg_stars', g_avg)
    user_funny = uf.get('user_funny', 0)
    user_cool = uf.get('user_cool', 0)
    chk_cnt = checkin_d.get(bus_id, 0)

    if user_avg is None:
        user_avg = g_avg 
    
    return [bus_stars, bus_rev_cnt, bus_price, user_reviewcnt, user_use, user_fans, user_avg, user_funny, user_cool, chk_cnt]
