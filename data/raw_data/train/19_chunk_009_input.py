def build_prefix_sums(values):
    prefix_sums = [0] * len(values)
    prefix_sums[0] = values[0]
    for index in range(1, len(values)):
        prefix_sums[index] = prefix_sums[index - 1] + values[index]
    return prefix_sums


def range_sum(prefix_sums, left_index, right_index):
    if left_index == 0:
        return prefix_sums[right_index]
    return prefix_sums[right_index] - prefix_sums[left_index - 1]


def subarrays_with_sum(values, target_sum):
    indexes_by_prefix_sum = {0: [-1]}
    current_sum = 0
    count = 0
    subarrays = []

    for index, value in enumerate(values):
        current_sum += value
        needed_sum = current_sum - target_sum
        if needed_sum in indexes_by_prefix_sum:
            for start_index in indexes_by_prefix_sum[needed_sum]:
                subarrays.append(values[start_index + 1:index + 1])
                count += 1
        indexes_by_prefix_sum.setdefault(current_sum, []).append(index)
    return count, subarrays


numbers = [2, 7, 17, 11]
prefix_sums = build_prefix_sums(numbers)
print(prefix_sums)
print(range_sum(prefix_sums, 1, 3))
print(subarrays_with_sum([1, 2, 3, 4], 3))
