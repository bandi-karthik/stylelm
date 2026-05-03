def quick_sort(values):
    if len(values) <= 1:
        return values

    pivot = values[-1]
    smaller_values = []
    larger_values = []
    for value in values[:-1]:
        if value < pivot:
            smaller_values.append(value)
        else:
            larger_values.append(value)
    return quick_sort(smaller_values) + [pivot] + quick_sort(larger_values)


def counting_sort(values):
    counts = [0] * (max(values) + 1)
    for value in values:
        counts[value] += 1

    sorted_values = []
    for value, frequency in enumerate(counts):
        sorted_values.extend([value] * frequency)
    return sorted_values


def merge_sort(values):
    if len(values) <= 1:
        return values

    middle = len(values) // 2
    left_values = merge_sort(values[:middle])
    right_values = merge_sort(values[middle:])
    left_index = 0
    right_index = 0
    merged_values = []

    while left_index < len(left_values) and right_index < len(right_values):
        if left_values[left_index] < right_values[right_index]:
            merged_values.append(left_values[left_index])
            left_index += 1
        else:
            merged_values.append(right_values[right_index])
            right_index += 1

    merged_values.extend(left_values[left_index:])
    merged_values.extend(right_values[right_index:])
    return merged_values


sample_values = [7, 12, 9, 11, 3, 1]
print(quick_sort(sample_values[:]))
print(counting_sort(sample_values))
print(merge_sort(sample_values))
