def is_probably_seen(bit_array, hash_values):
    return all(bit_array[position] == 1 for position in hash_values)


def add_to_filter(bit_array, hash_values):
    for position in hash_values:
        bit_array[position] = 1


def calculate_stream_fpr(stream_users, bit_array, observed_users):
    false_positives = 0
    true_negatives = 0

    for user_id in stream_users:
        hash_values = bloom_filter_hashes(user_id)
        predicted_seen = is_probably_seen(bit_array, hash_values)

        if user_id not in observed_users:
            if predicted_seen:
                false_positives += 1
            else:
                true_negatives += 1

        add_to_filter(bit_array, hash_values)
        observed_users.add(user_id)

    denominator = false_positives + true_negatives
    return 0 if denominator == 0 else false_positives / denominator


def write_fpr_results(output_path, results):
    with open(output_path, 'w') as output_file:
        output_file.write('Time,FPR\n')
        for time_index, false_positive_rate in results:
            output_file.write(f'{time_index},{false_positive_rate}\n')


if __name__ == "__main__":
    start_time = time.time()
    input_file = sys.argv[1]
    stream_size = int(sys.argv[2])
    number_of_asks = int(sys.argv[3])
    output_file = sys.argv[4]

    bit_array = [0] * BIT_ARRAY_SIZE
    observed_users = set()
    black_box = BlackBox()
    results = []

    for time_index in range(number_of_asks):
        stream_users = black_box.ask(input_file, stream_size)
        fpr = calculate_stream_fpr(stream_users, bit_array, observed_users)
        results.append((time_index, fpr))

    write_fpr_results(output_file, results)
    print(f"Duration: {time.time() - start_time}")
