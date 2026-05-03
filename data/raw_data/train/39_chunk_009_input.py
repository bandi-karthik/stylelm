def join_reviews_and_businesses(spark_context, review_path, business_path):
    review_stars = (spark_context.textFile(review_path)
                    .map(json.loads)
                    .map(lambda r: (r['business_id'], r['stars'])))
    biz_cities = (spark_context.textFile(business_path)
                  .map(json.loads)
                  .map(lambda b: (b['business_id'], b['city'])))
    return review_stars.join(biz_cities)


def aggregate_city_stars(joined_rdd):
    return (joined_rdd
            .map(lambda x: (x[1][1], (x[1][0], 1)))
            .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1])))


joined = join_reviews_and_businesses(spark_context, review_filepath, business_filepath)
city_totals = aggregate_city_stars(joined)
