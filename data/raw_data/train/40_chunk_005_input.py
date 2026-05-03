def format_itemsets(itemsets):
    sorted_itemsets = sorted(itemsets, key=lambda x: (len(x), x))
    groups = {}
    for itemset in sorted_itemsets:
        size = len(itemset)
        if size not in groups:
            groups[size] = []
        if size == 1:
            formatted = f"('{itemset[0]}')"
        else:
            formatted = str(itemset)
        groups[size].append(formatted)

    return "\n\n".join(",".join(items) for items in groups.values())
