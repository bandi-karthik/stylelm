    user_idx = data.map(lambda x:x[0]).distinct().zipWithIndex().collectAsMap()
    new = len(user_idx)

    # removing shuffle with broadcast 
    user_idx_broad = sp.broadcast(user_idx)

    business_user_idx = data.map(lambda x: (x[1], user_idx_broad.value[x[0]])).groupByKey().mapValues(lambda x:set(x)).collectAsMap()

    # as given in the homework, to get the similarity of >=0.5, I will use the below values
    total_hashes = 50
    total_bands = 25
    rows_per_band = 2 
    # the values give me a P values of approax 0.99

    prime_val = next_prime(new)
    random.seed(50) # using random fixed seed so the output will alawys be the same

    hash_params = []
    for i in range(total_hashes):
        a = random.randint(1, prime_val-1)
        b = random.randint(0,prime_val-1)
        hash_params.append((a,b))

    signature_matrix = sig_matrix(business_user_idx, hash_params, prime_val, total_hashes)
    candidates = LSH(sig_matrix, total_bands, rows_per_band)
