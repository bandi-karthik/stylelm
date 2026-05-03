def apriori_on_partition(partition, total_baskets, support):
    baskets = [frozenset(items) for items in partition]
    if not baskets:
        return []

    local_support = math.ceil(support * len(baskets) / total_baskets)
    item_counts = {}
    for basket in baskets:
        for item in basket:
            item_counts[item] = item_counts.get(item, 0) + 1

    prev_frequent = [(item,) for item, cnt in item_counts.items() if cnt >= local_support]
    all_frequent = list(prev_frequent)
    k = 2

    while prev_frequent:
        prev_set = set(prev_frequent)
        if k == 2:
            items = sorted(s[0] for s in prev_frequent)
            candidates = [(items[i], items[j]) for i in range(len(items)) for j in range(i + 1, len(items))]
        else:
            seen = set()
            candidates = []
            for i in range(len(prev_frequent)):
                for j in range(i + 1, len(prev_frequent)):
                    s1, s2 = prev_frequent[i], prev_frequent[j]
                    if s1[:k - 2] != s2[:k - 2]:
                        continue
                    merged = tuple(sorted(set(s1) | set(s2)))
                    if len(merged) != k or merged in seen:
                        continue
                    if all(merged[:m] + merged[m + 1:] in prev_set for m in range(k)):
                        seen.add(merged)
                        candidates.append(merged)
            candidates.sort()

        if not candidates:
            break

        frozen = {c: frozenset(c) for c in candidates}
        counts = {}
        for basket in baskets:
            for c in candidates:
                if frozen[c].issubset(basket):
                    counts[c] = counts.get(c, 0) + 1

        prev_frequent = sorted(c for c, cnt in counts.items() if cnt >= local_support)
        all_frequent.extend(prev_frequent)
        k += 1

    return all_frequent
