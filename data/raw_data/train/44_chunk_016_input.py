def extract_user_fields(user_features, user_id, global_avg):
    uf = user_features.get(user_id, {})
    return {
        'avg_stars': uf.get('user_avg_stars') or global_avg,
        'review_cnt': uf.get('user_review_cnt', 0),
        'useful': uf.get('user_use', 0),
        'funny': uf.get('user_funny', 0),
        'cool': uf.get('user_cool', 0),
        'fans': uf.get('user_fans', 0),
        'compliments': uf.get('user_cur_sum', 0),
        'friends': uf.get('user_friend_cnt', 0),
        'years': uf.get('user_yelp_years', 0),
        'elite': uf.get('user_elite_count', 0)
    }
