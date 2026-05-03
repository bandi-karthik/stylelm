import sys
import json
from pyspark import SparkContext


def load_reviews(sc, review_file):
    return sc.textFile(review_file).map(json.loads).persist()


def count_reviews_for_year(reviews, year):
    return reviews.filter(lambda review: str(year) in review.get("date", "")).count()


def count_unique_users(reviews):
    return (reviews
            .map(lambda review: review.get("user_id"))
            .filter(lambda user_id: user_id is not None)
            .distinct()
            .count())


def get_top_review_counts(reviews, field_name, limit=10):
    return (reviews
            .map(lambda review: (review[field_name], 1))
            .reduceByKey(lambda first, second: first + second)
            .takeOrdered(limit, key=lambda pair: (-pair[1], pair[0])))


def count_valid_businesses(reviews):
    return (reviews
            .filter(lambda review: review.get("business_id") is not None and review.get("review_id") is not None)
            .map(lambda review: review["business_id"])
            .distinct()
            .count())


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]

    spark_context = SparkContext(appName="task1")
    reviews = load_reviews(spark_context, review_filepath)

    result = {
        "n_review": reviews.count(),
        "n_review_2018": count_reviews_for_year(reviews, 2018),
        "n_user": count_unique_users(reviews),
        "top10_user": get_top_review_counts(reviews, "user_id"),
        "n_business": count_valid_businesses(reviews),
        "top10_business": get_top_review_counts(reviews, "business_id")
    }

    with open(output_filepath, "w") as output_file:
        json.dump(result, output_file)

    reviews.unpersist()
    spark_context.stop()
