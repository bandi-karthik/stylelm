def run_local_apriori(basket_rdd, total_baskets, support):
    candidates_rdd = basket_rdd.mapPartitions(
        lambda partition: freq_items_apriori(partition, total_baskets, support)
    )
    return list(set(candidates_rdd.distinct().collect()))


def global_count_with_broadcast(spark_context, basket_rdd, candidates, support):
    candidate_sets = {c: frozenset(c) for c in candidates}
    candidates_bc = spark_context.broadcast(candidates)
    candidate_sets_bc = spark_context.broadcast(candidate_sets)

    def count_partition(partition):
        local_counts = {}
        valid = candidates_bc.value
        frozen = candidate_sets_bc.value
        for basket in partition:
            basket_set = frozenset(basket)
            for candidate in valid:
                if frozen[candidate].issubset(basket_set):
                    local_counts[candidate] = local_counts.get(candidate, 0) + 1
        return local_counts.items()

    return (basket_rdd
            .mapPartitions(count_partition)
            .reduceByKey(lambda a, b: a + b)
            .filter(lambda x: x[1] >= support)
            .map(lambda x: x[0])
            .collect())


candidates = run_local_apriori(basket_rdd, total_baskets, support)
frequent_itemsets = global_count_with_broadcast(spark_context, basket_rdd, candidates, support)
