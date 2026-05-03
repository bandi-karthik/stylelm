import sys
import json
import time
from pyspark import SparkContext


def compute_city_star_totals(spark_context, review_filepath, business_filepath):
    reviews = spark_context.textFile(review_filepath).map(json.loads)
    businesses = spark_context.textFile(business_filepath).map(json.loads)

    review_stars = reviews.map(lambda r: (r['business_id'], r['stars']))
    business_cities = businesses.map(lambda b: (b['business_id'], b['city']))

    joined = review_stars.join(business_cities)
    city_star_pairs = joined.map(lambda x: (x[1][1], (x[1][0], 1)))
    city_totals = city_star_pairs.reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return city_totals
