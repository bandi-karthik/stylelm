def count_subarrays_with_xor(values, target_xor):
    prefix_counts = {0: 1}
    current_xor = 0
    count = 0

    for value in values:
        current_xor ^= value
        required_xor = current_xor ^ target_xor
        count += prefix_counts.get(required_xor, 0)
        prefix_counts[current_xor] = prefix_counts.get(current_xor, 0) + 1
    return count


def print_equilibrium_indexes(values):
    prefix_sum = [0] * len(values)
    prefix_sum[0] = values[0]
    for index in range(1, len(values)):
        prefix_sum[index] = prefix_sum[index - 1] + values[index]

    for index in range(len(values) - 1):
        left_sum = prefix_sum[index - 1] if index > 0 else 0
        right_sum = prefix_sum[-1] - prefix_sum[index]
        if left_sum == right_sum:
            print('exists at index ', index)


def product_except_self(values):
    prefix_product = [1] * len(values)
    suffix_product = [1] * len(values)

    for index in range(1, len(values)):
        prefix_product[index] = prefix_product[index - 1] * values[index - 1]
    for index in range(len(values) - 2, -1, -1):
        suffix_product[index] = suffix_product[index + 1] * values[index + 1]

    return [prefix_product[index] * suffix_product[index] for index in range(len(values))]


print(count_subarrays_with_xor([4, 2, 2, 6, 4], 6))
print_equilibrium_indexes([-7, 1, 5, 2, -4, 3, 0])
print(product_except_self([1, 2, 3, 4]))
