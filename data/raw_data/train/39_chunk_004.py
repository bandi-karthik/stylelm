    result_b = {
        "m1": end_time_m1,
        "m2": end_time_m2,
        "reason" : "as method 2 uses spark sorting it does the shuffling which will be slow this will drag the parallelism, where as python tim sort will be fast as the data will be aggregated to the driver. so Method 1 is faster than method 2 as test_review is small, maybe if we had so many hefty records then method 2 will be better"
    }

    with open(output_filepath_b, 'w') as f:
        json.dump(result_b, f)

    spark_c_initial.stop()
