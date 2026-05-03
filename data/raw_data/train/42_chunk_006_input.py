def generate_hash_params(num_hashes, prime_val, seed=50):
    random.seed(seed)
    return [(random.randint(1, prime_val - 1), random.randint(0, prime_val - 1))
            for _ in range(num_hashes)]


num_hashes = 50
num_bands = 25
rows_per_band = 2

prime_val = next_prime(num_users)
hash_params = generate_hash_params(num_hashes, prime_val)

signature_matrix = build_signature_matrix(business_user_sets, hash_params, prime_val)
candidates = lsh_candidate_pairs(signature_matrix, num_bands, rows_per_band)
