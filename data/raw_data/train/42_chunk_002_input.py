def build_signature_matrix(business_user_sets, hash_params, prime_val):
    num_hashes = len(hash_params)
    matrix = {}
    for business_id, user_indices in business_user_sets.items():
        min_hashes = [float('inf')] * num_hashes
        for user_index in user_indices:
            for k, (a, b) in enumerate(hash_params):
                h = (a * user_index + b) % prime_val
                if h < min_hashes[k]:
                    min_hashes[k] = h
        matrix[business_id] = min_hashes
    return matrix
