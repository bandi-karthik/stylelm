def lsh_candidate_pairs(signature_matrix, num_bands, rows_per_band):
    candidates = set()
    for band_idx in range(num_bands):
        start = band_idx * rows_per_band
        end = start + rows_per_band
        buckets = {}
        for entity_id, signature in signature_matrix.items():
            band_key = tuple(signature[start:end])
            buckets.setdefault(band_key, []).append(entity_id)
        for bucket in buckets.values():
            if len(bucket) > 1:
                for i in range(len(bucket)):
                    for j in range(i + 1, len(bucket)):
                        pair = (bucket[i], bucket[j]) if bucket[i] < bucket[j] else (bucket[j], bucket[i])
                        candidates.add(pair)
    return candidates
