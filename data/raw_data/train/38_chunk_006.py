if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    n_partition = int(sys.argv[3])

    spark_c_initial = sc(appName="task2")
    text_rdd = spark_c_initial.textFile(review_filepath)
    reviews = text_rdd.map(json.loads)

    old = reviews.map(lambda x:(x['business_id'],1))
    old_part_count = old.getNumPartitions()
    old_buckets_len = old.glom().map(len).collect()

    old_start_time = time.time()
    old_business10 = old.reduceByKey(lambda a, b: a + b)
    old_business_ordered = order_result(10, old_business10)
    old_total_time = time.time() - old_start_time

    # from the professor hint, to stop the shuffle , 
    # I will first put the same records together so they do not get shuffle
    new = reviews.map(lambda x: (x['business_id'],1))
    # sending them to the buckets on mod partition
    new = new.partitionBy(n_partition, lambda key: hash(key) % n_partition)
    new_part_count = new.getNumPartitions()
    new_buckets_len = new.glom().map(len).collect()

    new_start_time = time.time()
    new_business10 = new.reduceByKey(lambda a, b: a + b)
    new_business_ordered = order_result(10, new_business10)
    new_total_time = time.time() - new_start_time
