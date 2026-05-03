import sys
import json
from pyspark import SparkContext


def create_spark_context(app_name):
    return SparkContext(appName=app_name)


def load_reviews(spark_context, filepath):
    return spark_context.textFile(filepath).map(json.loads).persist()


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]

    spark_context = create_spark_context("task1")
    reviews = load_reviews(spark_context, review_filepath)
