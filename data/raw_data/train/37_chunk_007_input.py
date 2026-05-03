def compute_entity_stats(reviews_rdd, id_field, filter_fn=None, top_n=10):
    if filter_fn is not None:
        filtered = reviews_rdd.filter(filter_fn)
    else:
        filtered = reviews_rdd
    unique_count = filtered.map(lambda r: r[id_field]).filter(lambda x: x is not None).distinct().count()
    top_n_result = (reviews_rdd
                    .map(lambda r: (r[id_field], 1))
                    .reduceByKey(lambda a, b: a + b)
                    .takeOrdered(top_n, key=lambda x: (-x[1], x[0])))
    return unique_count, top_n_result


n_user, top10_users = compute_entity_stats(
    reviews,
    id_field='user_id'
)

n_business, top10_businesses = compute_entity_stats(
    reviews,
    id_field='business_id',
    filter_fn=lambda r: r.get('business_id') is not None and r.get('review_id') is not None
)
