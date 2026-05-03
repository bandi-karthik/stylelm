import sys
import json
from pyspark import SparkContext


def setup_and_count(review_filepath):
    ctx = SparkContext(appName="task1")
    reviews = ctx.textFile(review_filepath).map(json.loads).persist()
    total = reviews.count()
    count_2018 = reviews.filter(lambda r: '2018' in r.get('date', '')).count()
    return ctx, reviews, total, count_2018


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    spark_context, reviews, total_reviews, reviews_2018 = setup_and_count(review_filepath)
