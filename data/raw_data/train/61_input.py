import sys
import json
import time
from pyspark import SparkContext


def build_city_star_totals(sc, review_file, business_file):
    reviews = sc.textFile(review_file).map(json.loads)
    businesses = sc.textFile(business_file).map(json.loads)

    business_stars = reviews.map(lambda review: (review["business_id"], review["stars"]))
    business_cities = businesses.map(lambda business: (business["business_id"], business["city"]))

    return (business_stars
            .join(business_cities)
            .map(lambda item: (item[1][1], (item[1][0], 1)))
            .reduceByKey(lambda first, second: (first[0] + second[0], first[1] + second[1])))


def calculate_average_stars(city_totals):
    return city_totals.mapValues(lambda value: value[0] / value[1])


def write_city_results(output_file, city_averages):
    sorted_rows = sorted(city_averages, key=lambda row: (-row[1], row[0]))
    with open(output_file, "w") as file_obj:
        file_obj.write("city,stars\n")
        for city, stars in sorted_rows:
            file_obj.write(f"{city},{stars}\n")


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    business_filepath = sys.argv[2]
    output_filepath_a = sys.argv[3]
    output_filepath_b = sys.argv[4]

    spark_context = SparkContext(appName="task3")

    city_totals = build_city_star_totals(spark_context, review_filepath, business_filepath).persist()
    city_average_rdd = calculate_average_stars(city_totals)
    write_city_results(output_filepath_a, city_average_rdd.collect())

    method_one_start = time.time()
    method_one_values = calculate_average_stars(build_city_star_totals(spark_context, review_filepath, business_filepath)).collect()
    method_one_top = sorted(method_one_values, key=lambda row: (-row[1], row[0]))[:10]
    print(method_one_top)
    method_one_time = time.time() - method_one_start

    method_two_start = time.time()
    method_two_top = (calculate_average_stars(build_city_star_totals(spark_context, review_filepath, business_filepath))
                      .sortBy(lambda row: (-row[1], row[0]))
                      .take(10))
    print(method_two_top)
    method_two_time = time.time() - method_two_start

    comparison = {
        "m1": method_one_time,
        "m2": method_two_time,
        "reason": "Method 1 collects aggregated city averages and sorts them locally, while Method 2 performs distributed Spark sorting with shuffle overhead. For this input size, local sorting is faster."
    }

    with open(output_filepath_b, "w") as output_file:
        json.dump(comparison, output_file)

    city_totals.unpersist()
    spark_context.stop()
