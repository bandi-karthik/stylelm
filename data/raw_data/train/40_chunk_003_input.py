def generate_candidates_k(prev_frequent, k, prev_frequent_set):
    candidates = []
    seen = set()
    n = len(prev_frequent)
    for i in range(n):
        for j in range(i + 1, n):
            s1, s2 = prev_frequent[i], prev_frequent[j]
            if s1[:k - 2] != s2[:k - 2]:
                continue
            merged = tuple(sorted(set(s1) | set(s2)))
            if len(merged) != k or merged in seen:
                continue
            all_subsets_frequent = all(
                merged[:m] + merged[m + 1:] in prev_frequent_set
                for m in range(k)
            )
            if all_subsets_frequent:
                seen.add(merged)
                candidates.append(merged)
    return sorted(candidates)


current_values = generate_candidates_k(prev_frequent, k, prev_frequent_set)
