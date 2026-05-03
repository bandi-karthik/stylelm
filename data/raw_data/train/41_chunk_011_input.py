def build_and_cache_baskets(data_rdd, min_basket_size):
    baskets = (data_rdd
               .groupByKey()
               .map(lambda x: list(set(x[1])))
               .filter(lambda b: len(b) > min_basket_size))
    baskets.persist()
    return baskets, baskets.count()


def find_local_candidates(basket_rdd, total, support):
    raw = basket_rdd.mapPartitions(lambda p: freq_items_apriori(p, total, support))
    return list(set(raw.distinct().collect()))


basket_rdd, total_bask = build_and_cache_baskets(data, filter_thresh)
distinct_values = find_local_candidates(basket_rdd, total_bask, support)
