def extract_business_features(line):
    record = json.loads(line)
    business_id = record.get('business_id', '')

    attributes = record.get('attributes') or {}
    price_range = None
    if isinstance(attributes, dict):
        raw_price = attributes.get('RestaurantPriceRange2')
        if raw_price is not None:
            price_range = int(raw_price)

    categories = record.get('categories') or ''
    category_count = len(categories.split(',')) if isinstance(categories, str) and categories else 0

    features = {
        'bus_stars': record.get('stars'),
        'bus_review_cnt': record.get('review_count', 0),
        'bus_open': record.get('is_open', 0),
        'bus_lati': record.get('latitude'),
        'bus_longi': record.get('longitude'),
        'bus_price_range': price_range,
        'bus_cat_count': category_count
    }
    return business_id, features
