def extract_user_features(line):
    record = json.loads(line)
    user_id = record.get('user_id', '')

    compliment_total = sum(int(v) for k, v in record.items() if k.startswith('compliment_'))

    friends_raw = record.get('friends', 'None')
    friend_count = len(friends_raw.split(',')) if friends_raw and friends_raw != 'None' else 0

    yelping_since = record.get('yelping_since', '2018-01-01')
    yelp_years = 2022 - int(yelping_since.split('-')[0])

    elite_raw = record.get('elite', 'None')
    elite_count = len(str(elite_raw).split(',')) if elite_raw and elite_raw != 'None' else 0

    features = {
        'user_review_cnt': record.get('review_count', 0),
        'user_avg_stars': record.get('average_stars'),
        'user_use': record.get('useful', 0),
        'user_funny': record.get('funny', 0),
        'user_cool': record.get('cool', 0),
        'user_fans': record.get('fans', 0),
        'user_cur_sum': compliment_total,
        'user_friend_cnt': friend_count,
        'user_yelp_years': yelp_years,
        'user_elite_count': elite_count
    }
    return user_id, features
