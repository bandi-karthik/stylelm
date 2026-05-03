def parse_business_features(line):
    record = json.loads(line)
    attrs = record.get('attributes') or {}
    price = int(attrs['RestaurantsPriceRange2']) if isinstance(attrs, dict) and attrs.get('RestaurantsPriceRange2') else None
    return record.get('business_id', ''), {
        'bus_stars': record.get('stars'),
        'bus_review_cnt': record.get('review_count', 0),
        'bus_price_range': price
    }


def parse_user_features(line):
    record = json.loads(line)
    return record.get('user_id', ''), {
        'user_review_cnt': record.get('review_count'),
        'user_avg_stars': record.get('average_stars'),
        'user_use': record.get('useful', 0),
        'user_funny': record.get('funny', 0),
        'user_cool': record.get('cool', 0),
        'user_fans': record.get('fans', 0)
    }
