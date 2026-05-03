def build_partition_report(default_parts, default_buckets, default_time,
                           custom_parts, custom_buckets, custom_time):
    return {
        "default": {
            "n_partition": default_parts,
            "n_items": default_buckets,
            "exe_time": default_time
        },
        "customized": {
            "n_partition": custom_parts,
            "n_items": custom_buckets,
            "exe_time": custom_time
        }
    }


result = build_partition_report(
    old_part_count, old_buckets_len, old_total_time,
    new_part_count, new_buckets_len, new_total_time
)

with open(output_filepath, 'w') as f:
    json.dump(result, f)

spark_context.stop()
