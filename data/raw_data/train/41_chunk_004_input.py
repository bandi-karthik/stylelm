def son_phase1(basket_rdd, total_baskets, support):
    candidates_rdd = basket_rdd.mapPartitions(
        lambda p: freq_items_apriori(p, total_baskets, support)
    )
    return list(set(candidates_rdd.distinct().collect()))


def son_phase2(spark_context, basket_rdd, candidates, support):
    candidate_sets = {c: frozenset(c) for c in candidates}
    bc_candidates = spark_context.broadcast(candidates)
    bc_sets = spark_context.broadcast(candidate_sets)

    def count_partition(partition):
        counts = {}
        for basket in partition:
            basket_frozen = frozenset(basket)
            for c in bc_candidates.value:
                if bc_sets.value[c].issubset(basket_frozen):
                    counts[c] = counts.get(c, 0) + 1
        return counts.items()

    return (basket_rdd
            .mapPartitions(count_partition)
            .reduceByKey(lambda a, b: a + b)
            .filter(lambda x: x[1] >= support)
            .map(lambda x: x[0])
            .collect())


candidates = son_phase1(basket_rdd, total_bask, support)
frequent_itemsets = son_phase2(spark_context, basket_rdd, candidates, support)

with open(output_file, 'w') as f:
    f.write("Candidates:\n")
    f.write(format_itemsets(candidates) + "\n\n")
    f.write("Frequent Itemsets:\n")
    f.write(format_itemsets(frequent_itemsets))

end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
