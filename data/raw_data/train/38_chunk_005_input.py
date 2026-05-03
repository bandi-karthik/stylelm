def run_partitioning_experiment(reviews_rdd, n_partitions, top_n=10):
    keyed = reviews_rdd.map(lambda review: (review['business_id'], 1))

    default_part_count = keyed.getNumPartitions()
    default_bucket_sizes = keyed.glom().map(len).collect()
    t0 = time.time()
    default_top = keyed.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    default_time = time.time() - t0

    partitioned = keyed.partitionBy(n_partitions, lambda key: hash(key) % n_partitions)
    custom_part_count = partitioned.getNumPartitions()
    custom_bucket_sizes = partitioned.glom().map(len).collect()
    t1 = time.time()
    custom_top = partitioned.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    custom_time = time.time() - t1

    return (default_part_count, default_bucket_sizes, default_top, default_time,
            custom_part_count, custom_bucket_sizes, custom_top, custom_time)


(old_part_count, old_buckets_len, old_business_ordered, old_total_time,
 new_part_count, new_buckets_len, new_business_ordered, new_total_time) = run_partitioning_experiment(reviews, n_partition)
