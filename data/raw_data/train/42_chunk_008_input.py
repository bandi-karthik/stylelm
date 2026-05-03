def run_lsh_pipeline(business_user_sets, num_hashes, num_bands, rows_per_band, prime_val, seed=50):
    hash_params = generate_hash_params(num_hashes, prime_val, seed=seed)
    sig_mat = build_signature_matrix(business_user_sets, hash_params, prime_val)
    candidates = lsh_candidate_pairs(sig_mat, num_bands, rows_per_band)
    similar = []
    for a, b in candidates:
        sim = jaccard_similarity(business_user_sets[a], business_user_sets[b])
        if sim >= 0.5:
            similar.append((a, b, sim))
    return sorted(similar, key=lambda x: (x[0], x[1]))


prime_val = next_prime(num_users)
results = run_lsh_pipeline(business_user_sets, num_hashes=50, num_bands=25, rows_per_band=2, prime_val=prime_val)

with open(out_file, 'w') as f:
    f.write("business_id_1, business_id_2, similarity\n")
    for b1, b2, sim in results:
        f.write(f"{b1},{b2},{sim}\n")
