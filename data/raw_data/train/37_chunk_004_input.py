def get_top_n_by_review_count(reviews_rdd, n, key_field):
    return (reviews_rdd
            .map(lambda review: (review[key_field], 1))
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


top10_users = get_top_n_by_review_count(reviews, 10, 'user_id')
