def find_lsh_candidates(signature_matrix, n_bands, band_rows):
    candidate_set = set()
    for band in range(n_bands):
        lo, hi = band * band_rows, (band + 1) * band_rows
        band_buckets = {}
        for eid, sig in signature_matrix.items():
            bkey = tuple(sig[lo:hi])
            band_buckets.setdefault(bkey, []).append(eid)
        for members in band_buckets.values():
            if len(members) > 1:
                for i in range(len(members)):
                    for j in range(i + 1, len(members)):
                        a, b = members[i], members[j]
                        candidate_set.add((a, b) if a < b else (b, a))
    return candidate_set
