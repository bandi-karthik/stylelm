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
