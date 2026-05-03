def compute_minhash_signatures(entity_sets, hash_functions, prime):
    signatures = {}
    for entity, member_indices in entity_sets.items():
        mins = [float('inf')] * len(hash_functions)
        for idx in member_indices:
            for k, (a, b) in enumerate(hash_functions):
                h = (a * idx + b) % prime
                if h < mins[k]:
                    mins[k] = h
        signatures[entity] = mins
    return signatures
