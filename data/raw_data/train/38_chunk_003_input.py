def apply_custom_partitioning(rdd, n_partitions):
    return rdd.partitionBy(n_partitions, lambda key: hash(key) % n_partitions)


custom_rdd = reviews.map(lambda review: (review['business_id'], 1))
custom_rdd = apply_custom_partitioning(custom_rdd, n_partition)

new_part_count = custom_rdd.getNumPartitions()
new_buckets_len = custom_rdd.glom().map(len).collect()

start = time.time()
new_business_ordered = (custom_rdd
                        .reduceByKey(lambda a, b: a + b)
                        .takeOrdered(10, key=lambda x: (-x[1], x[0])))
new_total_time = time.time() - start
