def sig_matrix(user_idx, hash_p,prime_val, num_hashes): # this builds the signature matrix 
    matrix = {}
    for i,j in user_idx.items():
        cur = [float('inf')]* num_hashes
        for u in j:
            for k in range(num_hashes):
                a,b = hash_params[k]
                hash = (a*u + b)% prime_val 
                if hash < cur[k]:
                    cur[k] = hash 
        matrix[i] = cur
    
    return matrix

def LSH(sig_matrix, total_bands, rows_per_band):
    cur = set() # to store the cadidates using set

    for b in range(total_bands):
        start = b*rows_per_band
        end = start + rows_per_band

        buckets = {}
        for i,j in sig_matrix.items():
            check = tuple(j[start:end])
            buckets.setdefault(check,[]).append(i) # creating the new entieres and add to the old entries to the dict

        for k in buckets.values():
            if len(k) > 1:
                for i in range(len(k)):
                    for  j in range(i+1, len(k)):
                        if k[i]<k[j]:
                            pair_ans = (k[i],k[j])
                        else:
                            pair_ans = (k[j],k[i])
                        cur.add(pair_ans)
    return cur
