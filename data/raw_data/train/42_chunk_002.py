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
