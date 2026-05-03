def top_n_by_count(rdd, n):
    return rdd.takeOrdered(n, key=lambda x: (-x[1], x[0]))


def profile_rdd(keyed_rdd, top_n=10):
    n_partitions = keyed_rdd.getNumPartitions()
    bucket_sizes = keyed_rdd.glom().map(len).collect()
    start = time.time()
    aggregated = keyed_rdd.reduceByKey(lambda a, b: a + b)
    top = top_n_by_count(aggregated, top_n)
    elapsed = time.time() - start
    return n_partitions, bucket_sizes, top, elapsed


default_keyed = reviews.map(lambda r: (r['business_id'], 1))
old_part_count, old_buckets_len, old_business_ordered, old_total_time = profile_rdd(default_keyed)
