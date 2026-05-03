def write_timing_comparison(m1_time, m2_time, output_path, reason):
    result = {
        "m1": m1_time,
        "m2": m2_time,
        "reason": reason
    }
    with open(output_path, 'w') as f:
        json.dump(result, f)


explanation = (
    "Method 1 uses Python's built-in sort on collected data at the driver, "
    "which avoids a Spark shuffle. Method 2 uses Spark's sortBy which triggers "
    "a distributed shuffle across partitions — slower for small datasets. "
    "For larger datasets, Method 2 may scale better."
)

write_timing_comparison(end_time_m1, end_time_m2, output_filepath_b, explanation)
spark_context.stop()
