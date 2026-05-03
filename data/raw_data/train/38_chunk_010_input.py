def partition_and_profile(reviews_rdd, n_partitions, top_n=10):
    keyed = reviews_rdd.map(lambda r: (r['business_id'], 1))
    partitioned = keyed.partitionBy(n_partitions, lambda key: hash(key) % n_partitions)
    parts = partitioned.getNumPartitions()
    sizes = partitioned.glom().map(len).collect()
    t = time.time()
    top = partitioned.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    elapsed = time.time() - t
    return parts, sizes, top, elapsed


new_part_count, new_buckets_len, new_business_ordered, new_total_time = partition_and_profile(reviews, n_partition)
