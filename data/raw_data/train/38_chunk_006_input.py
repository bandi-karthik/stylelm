def compare_partition_strategies(spark_context, review_filepath, n_partitions, top_n=10):
    reviews = spark_context.textFile(review_filepath).map(json.loads)
    keyed = reviews.map(lambda r: (r['business_id'], 1))

    default_parts = keyed.getNumPartitions()
    default_buckets = keyed.glom().map(len).collect()
    t0 = time.time()
    default_top = keyed.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    default_time = time.time() - t0

    partitioned = keyed.partitionBy(n_partitions, lambda k: hash(k) % n_partitions)
    custom_parts = partitioned.getNumPartitions()
    custom_buckets = partitioned.glom().map(len).collect()
    t1 = time.time()
    custom_top = partitioned.reduceByKey(lambda a, b: a + b).takeOrdered(top_n, key=lambda x: (-x[1], x[0]))
    custom_time = time.time() - t1

    return default_parts, default_buckets, default_top, default_time, custom_parts, custom_buckets, custom_top, custom_time


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    n_partition = int(sys.argv[3])

    spark_context = SparkContext(appName="task2")
    (old_part_count, old_buckets_len, old_business_ordered, old_total_time,
     new_part_count, new_buckets_len, new_business_ordered, new_total_time) = compare_partition_strategies(spark_context, review_filepath, n_partition)
