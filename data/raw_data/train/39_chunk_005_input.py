def write_all_city_averages(spark_context, review_filepath, business_filepath, output_path):
    city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
    averages = sorted(city_totals.mapValues(lambda x: x[0] / x[1]).collect(), key=lambda x: (-x[1], x[0]))
    with open(output_path, 'w') as f:
        f.write("city,stars\n")
        for city, avg in averages:
            f.write(f"{city},{avg}\n")


def time_sort_method(spark_context, review_filepath, business_filepath, use_spark_sort=False):
    start = time.time()
    city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
    averages = city_totals.mapValues(lambda x: x[0] / x[1])
    if use_spark_sort:
        top10 = averages.sortBy(lambda x: (-x[1], x[0])).take(10)
    else:
        top10 = sorted(averages.collect(), key=lambda x: (-x[1], x[0]))[:10]
    return top10, time.time() - start


write_all_city_averages(spark_context, review_filepath, business_filepath, output_filepath_a)
top10_m1, end_time_m1 = time_sort_method(spark_context, review_filepath, business_filepath, use_spark_sort=False)
top10_m2, end_time_m2 = time_sort_method(spark_context, review_filepath, business_filepath, use_spark_sort=True)
