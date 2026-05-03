def build_feature_vector(user_id, bus_id, user_features, bus_features, checkin_counts, global_avg):
    uf = user_features.get(user_id, {})
    bf = bus_features.get(bus_id, {})

    bus_stars = bf.get('bus_stars') or global_avg
    bus_price = bf.get('bus_price_range') or 0
    user_avg = uf.get('user_avg_stars') or global_avg

    return [
        bus_stars,
        bf.get('bus_review_cnt', 0),
        bus_price,
        uf.get('user_review_cnt', 0),
        uf.get('user_use', 0),
        uf.get('user_fans', 0),
        user_avg,
        uf.get('user_funny', 0),
        uf.get('user_cool', 0),
        checkin_counts.get(bus_id, 0)
    ]
