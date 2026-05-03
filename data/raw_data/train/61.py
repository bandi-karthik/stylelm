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

if __name__ == "__main__":
    review_filepath = sys.argv[1]
    business_filepath = sys.argv[2]
    output_filepath_a = sys.argv[3]
    output_filepath_b = sys.argv[4]

    spark_c_initial = sc(appName="task3")

    total_c = load_return(all_cities=True)
    average_c = total_c.mapValues(lambda x: x[0] / x[1])
    all_cities = average_c.collect()
    all_cities_sorted = sorted(all_cities, key=lambda x: (-x[1], x[0]))

    with open(output_filepath_a, 'w') as f:
        f.write("city,stars\n")
        for city, stars in all_cities_sorted:
            f.write(f'{city},{stars}\n')

    # Method 1
    city_totals_m1, start_time_m1 = load_return()
    city_avg_m1 = city_totals_m1.mapValues(lambda x: x[0] / x[1]).collect()
    sorted_m1 = sorted(city_avg_m1, key=lambda x: (-x[1], x[0]))
    print(sorted_m1[:10])
    end_time_m1 = time.time() - start_time_m1

    # Method 2
    city_stars_m2, start_time_m2 = load_return()
    city_avg_m2 = city_stars_m2.mapValues(lambda x: x[0] / x[1])
    sorted_m2 = city_avg_m2.sortBy(lambda x: (-x[1], x[0])).take(10)
    print(sorted_m2)
    end_time_m2 = time.time() - start_time_m2

    result_b = {
        "m1": end_time_m1,
        "m2": end_time_m2,
        "reason" : "as method 2 uses spark sorting it does the shuffling which will be slow this will drag the parallelism, where as python tim sort will be fast as the data will be aggregated to the driver. so Method 1 is faster than method 2 as test_review is small, maybe if we had so many hefty records then method 2 will be better"
    }

    with open(output_filepath_b, 'w') as f:
        json.dump(result_b, f)

    spark_c_initial.stop()