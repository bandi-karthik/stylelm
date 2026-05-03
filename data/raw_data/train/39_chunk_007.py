    city_totals_m1, start_time_m1 = load_return()
    city_avg_m1 = city_totals_m1.mapValues(lambda x: x[0] / x[1]).collect()
    sorted_m1 = sorted(city_avg_m1, key=lambda x: (-x[1], x[0]))
    end_time_m1 = time.time() - start_time_m1

    city_stars_m2, start_time_m2 = load_return()
    city_avg_m2 = city_stars_m2.mapValues(lambda x: x[0] / x[1])
    sorted_m2 = city_avg_m2.sortBy(lambda x: (-x[1], x[0])).take(10)
    end_time_m2 = time.time() - start_time_m2

    result_b = {
        "m1": end_time_m1,
        "m2": end_time_m2,
        "reason" : "as method 2 uses spark sorting it does the shuffling which will be slow this will drag the parallelism, where as python tim sort will be fast as the data will be aggregated to the driver. so Method 1 is faster than method 2 as test_review is small, maybe if we had so many hefty records then method 2 will be better"
    }

    with open(output_filepath_b, 'w') as f:
        json.dump(result_b, f)

    spark_c_initial.stop()
