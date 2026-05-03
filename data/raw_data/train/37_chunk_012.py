    reviews_2018 = reviews.filter(lambda x: '2018' in x['date'])
    reviews_2018 = reviews_2018.count()

    n_user = reviews.map(lambda x: x['user_id'])
    # making sure all the users gave review
    n_user = n_user.filter(lambda x: x is not None)
    n_user = n_user.distinct().count()

    top10_user = reviews.map(lambda x: (x['user_id'], 1)).reduceByKey(lambda a, b: a + b)
    user_top10_orderd = top10_user.takeOrdered(10, key=lambda x: (-x[1], x[0]))
