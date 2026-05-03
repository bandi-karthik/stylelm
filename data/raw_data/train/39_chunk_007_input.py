def benchmark_sorting_methods(spark_context, review_filepath, business_filepath):
    def get_totals():
        return compute_city_star_totals(spark_context, review_filepath, business_filepath)

    t0 = time.time()
    m1_result = sorted(get_totals().mapValues(lambda x: x[0] / x[1]).collect(),
                       key=lambda x: (-x[1], x[0]))[:10]
    m1_time = time.time() - t0

    t1 = time.time()
    m2_result = (get_totals()
                 .mapValues(lambda x: x[0] / x[1])
                 .sortBy(lambda x: (-x[1], x[0]))
                 .take(10))
    m2_time = time.time() - t1
    return m1_time, m2_time


m1_time, m2_time = benchmark_sorting_methods(spark_context, review_filepath, business_filepath)
result_b = {
    "m1": m1_time, "m2": m2_time,
    "reason": "Python sort on collected data avoids Spark shuffle overhead; faster for small datasets."
}
with open(output_filepath_b, 'w') as f:
    json.dump(result_b, f)
spark_context.stop()
