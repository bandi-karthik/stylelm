    top10_user = reviews.map(lambda x: (x['user_id'], 1)).reduceByKey(lambda a, b: a + b)
    user_top10_orderd = top10_user.takeOrdered(10, key=lambda x: (-x[1], x[0]))
