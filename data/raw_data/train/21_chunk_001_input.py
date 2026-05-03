from collections import Counter


def count_greater_to_the_right_bruteforce(values):
    greater_counts = [0] * len(values)
    for left_index, current_value in enumerate(values):
        for right_value in values[left_index + 1:]:
            if right_value > current_value:
                greater_counts[left_index] += 1
    return greater_counts


def count_greater_and_smaller_with_merge(values):
    indexed_values = [(value, index) for index, value in enumerate(values)]
    greater_counts = [0] * len(indexed_values)
    smaller_counts = [0] * len(indexed_values)

    def merge_sort(items):
        if len(items) <= 1:
            return items

        middle = len(items) // 2
        left_items = merge_sort(items[:middle])
        right_items = merge_sort(items[middle:])
        merged = []
        left_pointer = 0
        right_pointer = 0

        while left_pointer < len(left_items) and right_pointer < len(right_items):
            if left_items[left_pointer][0] < right_items[right_pointer][0]:
                original_index = left_items[left_pointer][1]
                greater_counts[original_index] += len(right_items) - right_pointer
                merged.append(left_items[left_pointer])
                left_pointer += 1
            else:
                original_index = right_items[right_pointer][1]
                smaller_counts[original_index] += len(left_items) - left_pointer
                merged.append(right_items[right_pointer])
                right_pointer += 1

        merged.extend(left_items[left_pointer:])
        merged.extend(right_items[right_pointer:])
        return merged

    merge_sort(indexed_values)
    return greater_counts, smaller_counts


numbers = [2, 4, 1, 0, 7, 9, 10]
right_greater_counts = count_greater_to_the_right_bruteforce(numbers)
print(right_greater_counts)

merge_greater_counts, merge_smaller_counts = count_greater_and_smaller_with_merge(numbers)
