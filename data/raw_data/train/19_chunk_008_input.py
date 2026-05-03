def longest_consecutive_sequence(values):
    value_set = set(values)
    longest_length = 0
    for value in value_set:
        if value - 1 not in value_set:
            current_length = 1
            while value + current_length in value_set:
                current_length += 1
            longest_length = max(longest_length, current_length)
    return longest_length


def two_sum_sorted(values, target):
    left = 0
    right = len(values) - 1
    while left < right:
        current_sum = values[left] + values[right]
        if current_sum == target:
            return left, right
        if current_sum > target:
            right -= 1
        else:
            left += 1
    return None


def two_sum_hash(values, target):
    seen = {}
    for index, value in enumerate(values):
        missing_value = target - value
        if missing_value in seen:
            return seen[missing_value], index
        seen[value] = index
    return None


print(longest_consecutive_sequence([100, 4, 200, 1, 3, 2]))
print('found at ', two_sum_sorted([2, 7, 17, 11], 9))
print(two_sum_hash([2, 7, 17, 11], 9))
