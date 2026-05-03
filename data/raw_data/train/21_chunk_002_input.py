from collections import Counter


def build_rank_count_maps(values):
    value_counts = Counter(values)
    sorted_values = sorted(value_counts)
    smaller_than = {}
    greater_than = {}
    processed_count = 0
    total_count = len(values)

    for value in sorted_values:
        smaller_than[value] = processed_count
        greater_than[value] = total_count - processed_count - value_counts[value]
        processed_count += value_counts[value]

    return smaller_than, greater_than


numbers = [2, 4, 1, 0, 7, 9, 10, 10]
print(sorted(Counter(numbers)))
smaller, greater = build_rank_count_maps(numbers)
print(smaller)
print(greater)
