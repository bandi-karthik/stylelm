def compute_review_metrics(reviews_rdd, year_filter='2018'):
    total = reviews_rdd.count()
    year_count = reviews_rdd.filter(lambda r: year_filter in r.get('date', '')).count()
    unique_users = (reviews_rdd
                    .map(lambda r: r.get('user_id'))
                    .filter(lambda uid: uid is not None)
                    .distinct()
                    .count())
    return total, year_count, unique_users


total_reviews, reviews_2018, n_user = compute_review_metrics(reviews)
