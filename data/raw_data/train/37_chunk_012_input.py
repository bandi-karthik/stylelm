def year_count(reviews_rdd, year):
    return reviews_rdd.filter(lambda r: year in r.get('date', '')).count()


def distinct_non_null(reviews_rdd, field):
    return (reviews_rdd
            .map(lambda r: r.get(field))
            .filter(lambda v: v is not None)
            .distinct()
            .count())


def top_n_reviewers(reviews_rdd, field, n=10):
    return (reviews_rdd
            .map(lambda r: (r[field], 1))
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


reviews_2018 = year_count(reviews, '2018')
n_user = distinct_non_null(reviews, 'user_id')
top10_users = top_n_reviewers(reviews, 'user_id')
