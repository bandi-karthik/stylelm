def parse_business(line):
    r = json.loads(line)
    attrs = r.get('attributes') or {}
    price = int(attrs['RestaurantPriceRange2']) if isinstance(attrs, dict) and attrs.get('RestaurantPriceRange2') else None
    cats = r.get('categories') or ''
    cat_count = len(cats.split(',')) if cats else 0
    return r.get('business_id', ''), {
        'bus_stars': r.get('stars'), 'bus_review_cnt': r.get('review_count', 0),
        'bus_open': r.get('is_open', 0), 'bus_lati': r.get('latitude'),
        'bus_longi': r.get('longitude'), 'bus_price_range': price, 'bus_cat_count': cat_count
    }


def parse_user(line):
    r = json.loads(line)
    compliments = sum(int(v) for k, v in r.items() if k.startswith('compliment_'))
    friends = r.get('friends', 'None')
    friend_count = len(friends.split(',')) if friends and friends != 'None' else 0
    since = r.get('yelping_since', '2018-01-01')
    yelp_years = 2022 - int(since.split('-')[0])
    elite = r.get('elite', 'None')
    elite_count = len(str(elite).split(',')) if elite and elite != 'None' else 0
    return r.get('user_id', ''), {
        'user_review_cnt': r.get('review_count', 0), 'user_avg_stars': r.get('average_stars'),
        'user_use': r.get('useful', 0), 'user_funny': r.get('funny', 0),
        'user_cool': r.get('cool', 0), 'user_fans': r.get('fans', 0),
        'user_cur_sum': compliments, 'user_friend_cnt': friend_count,
        'user_yelp_years': yelp_years, 'user_elite_count': elite_count
    }
