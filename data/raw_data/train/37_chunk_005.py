    # making sure that every businees has a review id
    n_business = reviews.filter(lambda x : x['business_id'] is not None and x['review_id'] is not None)
    n_business = n_business.map(lambda x: x['business_id'])
    n_business =n_business.distinct().count()
