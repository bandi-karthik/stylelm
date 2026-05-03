    result = {
        "default": {
            "n_partition": old_part_count,
            "n_items": old_buckets_len,
            "exe_time": old_total_time
        },
        "customized": {
            "n_partition": new_part_count,
            "n_items": new_buckets_len,
            "exe_time": new_total_time
        }
    }

    with open(output_filepath, 'w') as f:
        json.dump(result, f)

    spark_c_initial.stop()
