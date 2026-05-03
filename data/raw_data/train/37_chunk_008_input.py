def run_review_analysis(review_filepath, output_filepath):
    spark_context = SparkContext(appName="task1")
    reviews = spark_context.textFile(review_filepath).map(json.loads).persist()

    total_reviews = reviews.count()
    reviews_2018 = reviews.filter(lambda r: '2018' in r.get('date', '')).count()

    n_user = (reviews
              .map(lambda r: r.get('user_id'))
              .filter(lambda uid: uid is not None)
              .distinct()
              .count())

    top10_users = (reviews
                   .map(lambda r: (r['user_id'], 1))
                   .reduceByKey(lambda a, b: a + b)
                   .takeOrdered(10, key=lambda x: (-x[1], x[0])))

    return spark_context, reviews, total_reviews, reviews_2018, n_user, top10_users


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    spark_context, reviews, total_reviews, reviews_2018, n_user, top10_users = run_review_analysis(review_filepath, output_filepath)
