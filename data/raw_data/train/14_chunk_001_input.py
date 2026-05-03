import sys
import time
import binascii
import statistics
from blackbox import BlackBox

HASH_PARAMETERS = [
    (1, 3, 104729), (2, 5, 104743), (3, 7, 104759), (5, 11, 104761),
    (7, 13, 104773), (11, 17, 104779), (13, 19, 104789), (17, 23, 104801),
    (19, 29, 104803), (23, 31, 104827), (29, 37, 104831), (31, 41, 104833),
    (37, 43, 104837), (41, 47, 104849), (43, 53, 104851), (47, 59, 104857),
    (53, 61, 104859), (59, 67, 104861), (61, 71, 104879), (67, 73, 104891),
]
NUMBER_OF_GROUPS = 4
GROUP_SIZE = len(HASH_PARAMETERS) // NUMBER_OF_GROUPS


def hash_user(user_id):
    user_number = int(binascii.hexlify(user_id.encode('utf8')), 16)
    return [(a * user_number + b) % prime for a, b, prime in HASH_PARAMETERS]


def count_trailing_zero_bits(value):
    if value == 0:
        return 0

    zero_count = 0
    while value & 1 == 0:
        zero_count += 1
        value >>= 1
    return zero_count


def estimate_distinct_count(users):
    max_zero_counts = [0] * len(HASH_PARAMETERS)

    for user_id in users:
        hash_values = hash_user(user_id)
        for index, hash_value in enumerate(hash_values):
            max_zero_counts[index] = max(max_zero_counts[index], count_trailing_zero_bits(hash_value))

    estimates = [2 ** zero_count for zero_count in max_zero_counts]
    grouped_estimates = []
    for group_index in range(NUMBER_OF_GROUPS):
        start = group_index * GROUP_SIZE
        end = start + GROUP_SIZE
        group = estimates[start:end]
        grouped_estimates.append(sum(group) / len(group))

    return int(statistics.median(grouped_estimates))


def write_estimates(output_path, results):
    with open(output_path, 'w') as output_file:
        output_file.write('Time,Ground Truth,Estimation\n')
        for time_index, actual_count, estimated_count in results:
            output_file.write(f'{time_index},{actual_count},{estimated_count}\n')


if __name__ == "__main__":
    start_time = time.time()
    input_file = sys.argv[1]
    stream_size = int(sys.argv[2])
    ask_count = int(sys.argv[3])
    output_file = sys.argv[4]

    black_box = BlackBox()
    results = []
    for time_index in range(ask_count):
        users = black_box.ask(input_file, stream_size)
        actual_count = len(set(users))
        estimated_count = estimate_distinct_count(users)
        results.append((time_index, actual_count, estimated_count))

    write_estimates(output_file, results)
    print(f"Duration: {time.time() - start_time}")
