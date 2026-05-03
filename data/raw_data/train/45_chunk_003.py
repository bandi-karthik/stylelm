def busfeatures(l):
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    stars = obj.get('stars',None)
    review_cnt = obj.get('review_count',0)

    attributes = obj.get('attributes',None)
    price_range = None 
    if attributes and isinstance(attributes,dict):
        cur = attributes.get('RestaurantsPriceRange2',None)
        if cur is not None:
            price_range = int(cur)
    
    return (bus_id, {
        "bus_stars": stars,
        "bus_review_cnt": review_cnt,
        "bus_price_range": price_range
    })

def usrfeatures(l):
    obj = json.loads(l)
    user_id = obj.get('user_id','')
    review_cnt = obj.get('review_count',None)
    avg_stars = obj.get('average_stars',None)
    use = obj.get('useful',0)
    cool = obj.get('cool',0)
    funny = obj.get('funny',0)
    fans = obj.get('fans',0)

    return (user_id, {
        "user_review_cnt": review_cnt,
        "user_avg_stars": avg_stars,
        "user_use": use,
        "user_funny": funny,
        "user_cool": cool,
        "user_fans": fans
    })
