def get_top_businesses(reviews_rdd, n):
    return (reviews_rdd
            .map(lambda review: (review['business_id'], 1))
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


def build_result(total_reviews, reviews_2018, n_user, top10_users, n_business, top10_businesses):
    return {
        "n_review": total_reviews,
        "n_review_2018": reviews_2018,
        "n_user": n_user,
        "top10_user": top10_users,
        "n_business": n_business,
        "top10_business": top10_businesses
    }


def save_result(result, output_filepath):
    with open(output_filepath, 'w') as f:
        json.dump(result, f)


top10_businesses = get_top_businesses(reviews, 10)
result = build_result(total_reviews, reviews_2018, n_user, top10_users, n_business, top10_businesses)
save_result(result, output_filepath)
spark_context.stop()
