def get_top_entities(reviews_rdd, field, n=10):
    return (reviews_rdd
            .map(lambda r: (r[field], 1))
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


def count_valid(reviews_rdd, field, require_review_id=False):
    if require_review_id:
        filtered = reviews_rdd.filter(lambda r: r.get(field) is not None and r.get('review_id') is not None)
    else:
        filtered = reviews_rdd.filter(lambda r: r.get(field) is not None)
    return filtered.map(lambda r: r[field]).distinct().count()


top10_users = get_top_entities(reviews, 'user_id')
n_business = count_valid(reviews, 'business_id', require_review_id=True)
top10_businesses = get_top_entities(reviews, 'business_id')

result = {
    "n_review": total_reviews, "n_review_2018": reviews_2018,
    "n_user": n_user, "top10_user": top10_users,
    "n_business": n_business, "top10_business": top10_businesses
}
with open(output_filepath, 'w') as f:
    json.dump(result, f)
spark_context.stop()
