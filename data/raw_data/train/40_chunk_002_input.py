def generate_pair_candidates(frequent_singletons):
    items = sorted([s[0] for s in frequent_singletons])
    candidates = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            candidates.append((items[i], items[j]))
    return candidates


k = 2
prev_frequent = singletons

while prev_frequent:
    prev_frequent_set = set(prev_frequent)
    if k == 2:
        current_values = generate_pair_candidates(prev_frequent)
