import sys
import time
import random
from itertools import combinations
from pyspark import SparkContext


def next_prime(number):
    candidate = number + 1
    while True:
        if candidate >= 2:
            is_prime = True
            for divisor in range(2, int(candidate ** 0.5) + 1):
                if candidate % divisor == 0:
                    is_prime = False
                    break
            if is_prime:
                return candidate
        candidate += 1


def build_signature_matrix(business_users, hash_functions, prime_value, num_hashes):
    signatures = {}
    for business_id, user_set in business_users.items():
        signature = [float("inf")] * num_hashes
        for user_index in user_set:
            for hash_index, (a_value, b_value) in enumerate(hash_functions):
                hash_value = (a_value * user_index + b_value) % prime_value
                if hash_value < signature[hash_index]:
                    signature[hash_index] = hash_value
        signatures[business_id] = signature
    return signatures


def get_lsh_candidates(signature_matrix, total_bands, rows_per_band):
    candidates = set()
    for band_index in range(total_bands):
        start = band_index * rows_per_band
        end = start + rows_per_band
        buckets = {}

        for business_id, signature in signature_matrix.items():
            band_signature = tuple(signature[start:end])
            buckets.setdefault(band_signature, []).append(business_id)

        for bucket_items in buckets.values():
            if len(bucket_items) > 1:
                for first, second in combinations(sorted(bucket_items), 2):
                    candidates.add((first, second))
    return candidates


def jaccard_similarity(first_set, second_set):
    union_size = len(first_set | second_set)
    if union_size == 0:
        return 0.0
    return len(first_set & second_set) / union_size


if __name__ == "__main__":
    start_time = time.time()

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    spark_context = SparkContext(appName="task1")
    spark_context.setLogLevel("ERROR")

    raw_data = spark_context.textFile(input_file)
    header = raw_data.first()
    rows = raw_data.filter(lambda line: line != header).map(lambda line: line.split(","))

    user_index = rows.map(lambda row: row[0]).distinct().zipWithIndex().collectAsMap()
    broadcast_user_index = spark_context.broadcast(user_index)

    business_users = (rows
                      .map(lambda row: (row[1], broadcast_user_index.value[row[0]]))
                      .groupByKey()
                      .mapValues(lambda users: set(users))
                      .collectAsMap())

    total_hashes = 50
    total_bands = 25
    rows_per_band = 2
    prime_value = next_prime(len(user_index))

    random.seed(50)
    hash_functions = [(random.randint(1, prime_value - 1), random.randint(0, prime_value - 1))
                      for _ in range(total_hashes)]

    signatures = build_signature_matrix(business_users, hash_functions, prime_value, total_hashes)
    candidates = get_lsh_candidates(signatures, total_bands, rows_per_band)

    similar_pairs = []
    for first_business, second_business in candidates:
        similarity = jaccard_similarity(business_users[first_business], business_users[second_business])
        if similarity >= 0.5:
            similar_pairs.append((first_business, second_business, similarity))

    similar_pairs.sort(key=lambda row: (row[0], row[1]))

    with open(output_file, "w") as output:
        output.write("business_id_1, business_id_2, similarity\n")
        for first_business, second_business, similarity in similar_pairs:
            output.write(f"{first_business},{second_business},{similarity}\n")

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
