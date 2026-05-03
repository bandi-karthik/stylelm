def count_distinct_users(reviews_rdd):
    return (reviews_rdd
            .map(lambda review: review.get('user_id'))
            .filter(lambda user_id: user_id is not None)
            .distinct()
            .count())


n_user = count_distinct_users(reviews)
