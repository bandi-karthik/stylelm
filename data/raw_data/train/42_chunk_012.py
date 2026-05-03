def next_prime(n):
    cur = n+1
    while True:
        is_prime = True
        if cur<2:
            is_prime = False
        else:
            end_range = int(cur**0.5)+1
            for i in range(2,end_range):
                if cur%i==0:
                    is_prime = False 
                    break 
        if is_prime:
            return cur 
        cur = cur + 1 

    prime_val = next_prime(new)

    random.seed(50) # using random fixed seed so the output will alawys be the same

    hash_params = []
    for i in range(total_hashes):
        a = random.randint(1, prime_val-1)
        b = random.randint(0,prime_val-1)
        hash_params.append((a,b))
