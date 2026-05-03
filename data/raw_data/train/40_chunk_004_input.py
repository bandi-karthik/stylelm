def count_candidates_in_baskets(candidates, baskets, local_support):
    candidate_sets = {c: frozenset(c) for c in candidates}
    counts = {}
    for basket in baskets:
        for candidate in candidates:
            if candidate_sets[candidate].issubset(basket):
                counts[candidate] = counts.get(candidate, 0) + 1
    return sorted([c for c, cnt in counts.items() if cnt >= local_support])


if not current_values:
    break

prev_frequent = count_candidates_in_baskets(current_values, baskets, local_support)
frequent_itemsets.extend(prev_frequent)
k += 1

return frequent_itemsets
