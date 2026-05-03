def find_frequent_items(baskets, min_support):
    item_freq = {}
    for basket in baskets:
        for item in basket:
            item_freq[item] = item_freq.get(item, 0) + 1
    return [(item,) for item, freq in item_freq.items() if freq >= min_support]


frequent_singletons = find_frequent_items(baskets, inner_support)
possible_values.extend(frequent_singletons)
