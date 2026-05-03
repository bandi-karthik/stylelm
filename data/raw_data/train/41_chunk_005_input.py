def generate_candidates(prev_frequent, k):
    prev_set = set(prev_frequent)
    if k == 2:
        items = sorted(s[0] for s in prev_frequent)
        return [(items[i], items[j])
                for i in range(len(items))
                for j in range(i + 1, len(items))]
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
    return sorted(candidates)


k = 2
prev_frequent = sort_ans
while prev_frequent:
    current_values = generate_candidates(prev_frequent, k)
