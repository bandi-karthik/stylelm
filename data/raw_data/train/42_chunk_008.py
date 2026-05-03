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

    ans = []
    for i,j in candidates:
        pre_ans_simmilarity = jaccard(business_user_idx[i], business_user_idx[j])
        if pre_ans_simmilarity>=0.5: # as per given in the homework 
            ans.append((i,j,pre_ans_simmilarity))

    ans.sort(key=lambda x:(x[0], x[1]))

    with open(out_file, 'w') as f:
        f.write("business_id_1, business_id_2, similarity\n")
        for i,j,s in ans:
            f.write(f"{i},{j},{s}\n")
