def order_result(rows, inp):
    return inp.takeOrdered(rows, key=lambda x: (-x[1], x[0]))

    old = reviews.map(lambda x:(x['business_id'],1))
    old_part_count = old.getNumPartitions()
    old_buckets_len = old.glom().map(len).collect()

    old_start_time = time.time()
    old_business10 = old.reduceByKey(lambda a, b: a + b)
    old_business_ordered = order_result(10, old_business10)
    old_total_time = time.time() - old_start_time
