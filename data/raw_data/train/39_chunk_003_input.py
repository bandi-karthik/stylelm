def method1_python_sort(spark_context, review_filepath, business_filepath):
    start = time.time()
    city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
    city_averages = city_totals.mapValues(lambda x: x[0] / x[1]).collect()
    top10 = sorted(city_averages, key=lambda x: (-x[1], x[0]))[:10]
    elapsed = time.time() - start
    return top10, elapsed


def method2_spark_sort(spark_context, review_filepath, business_filepath):
    start = time.time()
    city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
    top10 = (city_totals
             .mapValues(lambda x: x[0] / x[1])
             .sortBy(lambda x: (-x[1], x[0]))
             .take(10))
    elapsed = time.time() - start
    return top10, elapsed


top10_m1, end_time_m1 = method1_python_sort(spark_context, review_filepath, business_filepath)
top10_m2, end_time_m2 = method2_spark_sort(spark_context, review_filepath, business_filepath)
