def format_partition_results(default_stats, custom_stats):
    return {
        "default": {"n_partition": default_stats[0], "n_items": default_stats[1], "exe_time": default_stats[2]},
        "customized": {"n_partition": custom_stats[0], "n_items": custom_stats[1], "exe_time": custom_stats[2]}
    }


result = format_partition_results(
    (old_part_count, old_buckets_len, old_total_time),
    (new_part_count, new_buckets_len, new_total_time)
)
with open(output_filepath, 'w') as f:
    json.dump(result, f)
spark_context.stop()
