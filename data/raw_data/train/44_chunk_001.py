def busfeatures(l):
    # takng the businees fetures from this function from json
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    stars = obj.get('stars',None)
    review_cnt = obj.get('review_count',0)
    is_open = obj.get('is_open',0)
    lati = obj.get('latitude',None)
    longi = obj.get('longitude',None)

    attributes = obj.get('attributes',None)
    price_range = None 
    if attributes and isinstance(attributes,dict):
        cur = attributes.get('RestaurantPriceRange2',None)
        if cur is not None:
            price_range = int(cur)
    
    categories = obj.get('categories',None)
    cat_count = 0
    if categories and isinstance(categories,str):
        cur = categories.split(',')
        cat_count = len(cur)

    return (bus_id,{
        "bus_stars": stars,
        "bus_review_cnt": review_cnt,
        "bus_open": is_open,
        "bus_lati": lati,
        "bus_longi": longi,
        "bus_price_range": price_range,
        "bus_cat_count": cat_count
    })
