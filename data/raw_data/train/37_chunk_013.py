    # making sure that every businees has a review id
    n_business = reviews.filter(lambda x : x['business_id'] is not None and x['review_id'] is not None)
    n_business = n_business.map(lambda x: x['business_id'])
    n_business =n_business.distinct().count()

    business_top10 = reviews.map(lambda x: (x['business_id'], 1)).reduceByKey(lambda a, b: a + b)
    business_top10_ordered = business_top10.takeOrdered(10, key=lambda x: (-x[1], x[0]))
