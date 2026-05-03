def broadcast_and_count(spark_context, basket_rdd, candidates, support):
    frozen = {c: frozenset(c) for c in candidates}
    bc_cands = spark_context.broadcast(candidates)
    bc_frozen = spark_context.broadcast(frozen)

    def count_partition(partition):
        local = {}
        cands = bc_cands.value
        fsets = bc_frozen.value
        for basket in partition:
            bset = frozenset(basket)
            for c in cands:
                if fsets[c].issubset(bset):
                    local[c] = local.get(c, 0) + 1
        return local.items()

    return (basket_rdd
            .mapPartitions(count_partition)
            .reduceByKey(lambda a, b: a + b)
            .filter(lambda x: x[1] >= support)
            .map(lambda x: x[0])
            .collect())


frequent_itemsets = broadcast_and_count(spark_context, basket_rdd, distinct_values, support)
