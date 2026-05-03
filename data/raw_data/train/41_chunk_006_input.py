def format_frequent_itemsets(itemsets):
    by_size = {}
    for itemset in sorted(itemsets, key=lambda x: (len(x), x)):
        size = len(itemset)
        by_size.setdefault(size, [])
        by_size[size].append(f"('{itemset[0]}')" if size == 1 else str(itemset))
    return "\n\n".join(",".join(group) for group in by_size.values())
