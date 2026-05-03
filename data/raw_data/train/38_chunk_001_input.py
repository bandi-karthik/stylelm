import sys
import json
import time
from pyspark import SparkContext


def get_top_n_ordered(rdd, n):
    return rdd.takeOrdered(n, key=lambda x: (-x[1], x[0]))


def load_reviews(spark_context, filepath):
    return spark_context.textFile(filepath).map(json.loads)


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    n_partition = int(sys.argv[3])

    spark_context = SparkContext(appName="task2")
    reviews = load_reviews(spark_context, review_filepath)
