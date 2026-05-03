def valid_business_count(reviews_rdd):
    return (reviews_rdd
            .filter(lambda r: r.get('business_id') is not None and r.get('review_id') is not None)
            .map(lambda r: r['business_id'])
            .distinct()
            .count())


def top_businesses(reviews_rdd, n=10):
    return (reviews_rdd
            .map(lambda r: (r['business_id'], 1))
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


n_business = valid_business_count(reviews)
top10_businesses = top_businesses(reviews)
