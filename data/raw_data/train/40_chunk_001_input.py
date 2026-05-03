def get_frequent_singletons(baskets, inner_support):
    item_counts = {}
    for basket in baskets:
        for item in basket:
            item_counts[item] = item_counts.get(item, 0) + 1
    return [(item,) for item, count in item_counts.items() if count >= inner_support]


def freq_items_apriori(partition, total_baskets, support):
    baskets = [frozenset(items) for items in partition]
    n_baskets = len(baskets)

    if n_baskets == 0:
        return []

    local_support = math.ceil(support * (n_baskets / total_baskets))
    frequent_itemsets = []

    singletons = get_frequent_singletons(baskets, local_support)
    frequent_itemsets.extend(singletons)
