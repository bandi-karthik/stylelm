def makefv(user_id, bus_id, usr_feat, bus_feat, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_u_avg, train_b_avg, g_avg):
    # user and business pair
    uf = usr_feat.get(user_id,{})
    bf = bus_feat.get(bus_id,{})

    u_avg = uf.get("user_avg_stars", g_avg)
    if u_avg is None:
        u_avg = g_avg 
    
    user_rev_cnt = uf.get('user_review_cnt',0)
    user_use = uf.get("user_use",0)
    user_funny = uf.get("user_funny",0)
    user_cool = uf.get("user_cool",0)
    user_fans = uf.get("user_fans",0)
    user_cursum = uf.get('user_cur_sum',0)
    user_friends = uf.get('user_friend_cnt',0)
    user_years = uf.get('user_yelp_years',0)
    user_elite = uf.get('user_elite_count',0)

    b_stars = bf.get('bus_stars',g_avg)
    if b_stars is None:
        b_stars = g_avg
    bus_rev_cnt = bf.get('bus_review_cnt',0)
    bus_open = bf.get('bus_open',1)
    bus_lat = bf.get('bus_lati',0)
    if bus_lat is None:
        bus_lat = 0 
    bus_lon = bf.get('bus_longi',0)
    if bus_lon is None:
        bus_lon = 0 
    
    bus_price = bf.get('bus_price_range',2)
    if bus_price is None:
        bus_price = 2 
    bus_cats = bf.get('bus_cat_count',0)

    chk_cnt = checkin_d.get(bus_id,0)
    tip_bus = tip_bus_d.get(bus_id,0)
    tip_usr = tip_usr_d.get(user_id,0)
    pho_cnt = photo_d.get(bus_id,0)

    # trining set averages 
    t_usr_avg = train_u_avg.get(user_id,g_avg)
    t_bus_avg =  train_b_avg.get(bus_id,g_avg)

    avg_diff = u_avg - b_stars 

    return [
        u_avg,user_rev_cnt,user_use,user_funny,user_cool,
        user_fans, user_cursum, user_friends, user_years, user_elite,
        b_stars, bus_rev_cnt, bus_open, bus_lat, bus_lon,
        bus_price, bus_cats, chk_cnt, tip_bus, tip_usr,
        pho_cnt, t_usr_avg, t_bus_avg, avg_diff
    ]
