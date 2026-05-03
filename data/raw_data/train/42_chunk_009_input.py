def build_user_index(data_rdd, spark_context):
    user_to_idx = data_rdd.map(lambda row: row[0]).distinct().zipWithIndex().collectAsMap()
    idx_bc = spark_context.broadcast(user_to_idx)
    business_sets = (data_rdd
                     .map(lambda row: (row[1], idx_bc.value[row[0]]))
                     .groupByKey()
                     .mapValues(lambda indices: set(indices))
                     .collectAsMap())
    return user_to_idx, business_sets


def setup_lsh_params(num_users, num_hashes=50, seed=50):
    prime = next_prime(num_users)
    random.seed(seed)
    params = [(random.randint(1, prime - 1), random.randint(0, prime - 1)) for _ in range(num_hashes)]
    return prime, params


user_to_idx, business_user_sets = build_user_index(data, spark_context)
prime_val, hash_params = setup_lsh_params(len(user_to_idx))
signature_matrix = build_signature_matrix(business_user_sets, hash_params, prime_val)
candidates = lsh_candidate_pairs(signature_matrix, num_bands=25, rows_per_band=2)
