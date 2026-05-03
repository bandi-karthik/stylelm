def find_next_prime(n):
    candidate = n + 1
    while True:
        if all(candidate % i != 0 for i in range(2, int(candidate ** 0.5) + 1)):
            return candidate
        candidate += 1


def sample_hash_functions(prime_val, num_hashes, seed=50):
    random.seed(seed)
    return [(random.randint(1, prime_val - 1), random.randint(0, prime_val - 1))
            for _ in range(num_hashes)]


prime_val = find_next_prime(num_users)
hash_params = sample_hash_functions(prime_val, total_hashes)
