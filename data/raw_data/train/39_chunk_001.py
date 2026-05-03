import sys
import json
import time
from pyspark import SparkContext as sc

def load_return(all_cities=False):
    start_time = time.time()
    review = spark_c_initial.textFile(review_filepath).map(json.loads)
    business = spark_c_initial.textFile(business_filepath).map(json.loads)
    stars = review.map(lambda x: (x['business_id'], x['stars']))
    city = business.map(lambda x: (x['business_id'], x['city']))
    business_review = stars.join(city)
    values = business_review.map(lambda x: x[1])
    city_stars = values.map(lambda x: (x[1], (x[0], 1)))
    totals = city_stars.reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    if all_cities:
        return totals
    else:
        return totals, start_time
