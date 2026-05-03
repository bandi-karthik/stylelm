def count_singletons(baskets):
    counts = {}
    for basket in baskets:
        for item in basket:
            counts[item] = counts.get(item, 0) + 1
    return counts


def filter_frequent(counts, threshold):
    return sorted([(item,) for item, cnt in counts.items() if cnt >= threshold])


item_counts = count_singletons(baskets)
frequent_singles = filter_frequent(item_counts, local_support)
all_frequent = list(frequent_singles)
k = 2
prev_frequent = frequent_singles
