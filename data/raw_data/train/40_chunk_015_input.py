def filter_by_support(candidates, baskets, min_support):
    candidate_sets = {c: frozenset(c) for c in candidates}
    counts = {}
    for basket in baskets:
        for c in candidates:
            if candidate_sets[c].issubset(basket):
                counts[c] = counts.get(c, 0) + 1
    return sorted(c for c, cnt in counts.items() if cnt >= min_support)


if not current_values:
    break

prev_frequent = filter_by_support(current_values, baskets, local_support)
all_frequent.extend(prev_frequent)
k += 1
