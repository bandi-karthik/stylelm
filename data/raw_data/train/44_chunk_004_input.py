def build_feature_vector(user_id, bus_id, usr_feat, bus_feat, checkin_counts,
                         tip_bus_counts, tip_usr_counts, photo_counts,
                         train_user_avgs, train_bus_avgs, global_avg):
    uf = usr_feat.get(user_id, {})
    bf = bus_feat.get(bus_id, {})

    user_avg = uf.get('user_avg_stars') or global_avg
    bus_stars = bf.get('bus_stars') or global_avg
    bus_lat = bf.get('bus_lati') or 0
    bus_lon = bf.get('bus_longi') or 0
    bus_price = bf.get('bus_price_range') if bf.get('bus_price_range') is not None else 2

    return [
        user_avg,
        uf.get('user_review_cnt', 0),
        uf.get('user_use', 0),
        uf.get('user_funny', 0),
        uf.get('user_cool', 0),
        uf.get('user_fans', 0),
        uf.get('user_cur_sum', 0),
        uf.get('user_friend_cnt', 0),
        uf.get('user_yelp_years', 0),
        uf.get('user_elite_count', 0),
        bus_stars,
        bf.get('bus_review_cnt', 0),
        bf.get('bus_open', 1),
        bus_lat,
        bus_lon,
        bus_price,
        bf.get('bus_cat_count', 0),
        checkin_counts.get(bus_id, 0),
        tip_bus_counts.get(bus_id, 0),
        tip_usr_counts.get(user_id, 0),
        photo_counts.get(bus_id, 0),
        train_user_avgs.get(user_id, global_avg),
        train_bus_avgs.get(bus_id, global_avg),
        user_avg - bus_stars
    ]
