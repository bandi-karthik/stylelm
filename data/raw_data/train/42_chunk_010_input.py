def minhash_signatures(entity_sets, hash_params, prime):
    sigs = {}
    for eid, indices in entity_sets.items():
        mins = [float('inf')] * len(hash_params)
        for idx in indices:
            for k, (a, b) in enumerate(hash_params):
                h = (a * idx + b) % prime
                if h < mins[k]:
                    mins[k] = h
        sigs[eid] = mins
    return sigs


def band_hash_candidates(signatures, num_bands, rows_per_band):
    candidates = set()
    for band in range(num_bands):
        start, end = band * rows_per_band, (band + 1) * rows_per_band
        band_buckets = {}
        for eid, sig in signatures.items():
            key = tuple(sig[start:end])
            band_buckets.setdefault(key, []).append(eid)
        for bucket in band_buckets.values():
            if len(bucket) > 1:
                for i in range(len(bucket)):
                    for j in range(i + 1, len(bucket)):
                        a, b = (bucket[i], bucket[j]) if bucket[i] < bucket[j] else (bucket[j], bucket[i])
                        candidates.add((a, b))
    return candidates
