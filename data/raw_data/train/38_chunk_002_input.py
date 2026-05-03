def benchmark_rdd(rdd, top_n=10):
    partition_count = rdd.getNumPartitions()
    bucket_sizes = rdd.glom().map(len).collect()
    start = time.time()
    result = rdd.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    elapsed = time.time() - start
    return partition_count, bucket_sizes, result, elapsed


default_rdd = reviews.map(lambda review: (review['business_id'], 1))
old_part_count, old_buckets_len, old_business_ordered, old_total_time = benchmark_rdd(default_rdd)
