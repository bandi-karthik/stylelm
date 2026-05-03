def parse_yelp_tenure(yelping_since, reference_year=2022):
    return reference_year - int(yelping_since.split('-')[0])


def parse_elite_count(elite_field):
    if not elite_field or elite_field == 'None':
        return 0
    return len(str(elite_field).split(','))


def build_user_record(record):
    return {
        'user_review_cnt': record.get('review_count', 0),
        'user_avg_stars': record.get('average_stars'),
        'user_use': record.get('useful', 0),
        'user_funny': record.get('funny', 0),
        'user_cool': record.get('cool', 0),
        'user_fans': record.get('fans', 0),
        'user_cur_sum': sum(int(v) for k, v in record.items() if k.startswith('compliment_')),
        'user_friend_cnt': len(record.get('friends', 'None').split(',')) if record.get('friends') not in ('None', None) else 0,
        'user_yelp_years': parse_yelp_tenure(record.get('yelping_since', '2018-01-01')),
        'user_elite_count': parse_elite_count(record.get('elite'))
    }
