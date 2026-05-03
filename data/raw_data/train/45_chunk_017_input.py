def parse_business_record(line):
    obj = json.loads(line)
    attrs = obj.get('attributes') or {}
    price = int(attrs['RestaurantsPriceRange2']) if isinstance(attrs, dict) and 'RestaurantsPriceRange2' in attrs else None
    return obj.get('business_id', ''), {
        'bus_stars': obj.get('stars'), 'bus_review_cnt': obj.get('review_count', 0), 'bus_price_range': price
    }


def parse_user_record(line):
    obj = json.loads(line)
    return obj.get('user_id', ''), {
        'user_review_cnt': obj.get('review_count'), 'user_avg_stars': obj.get('average_stars'),
        'user_use': obj.get('useful', 0), 'user_funny': obj.get('funny', 0),
        'user_cool': obj.get('cool', 0), 'user_fans': obj.get('fans', 0)
    }
