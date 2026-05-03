from collections import Counter

# Brute force: count how many elements to the right are greater than each element
def count_greater_brute(arr):
    n = len(arr)
    result = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if arr[j] > arr[i]:
                result[i] += 1
    return result

a = [2, 4, 1, 0, 7, 9, 10]
print(count_greater_brute(a))

# Efficient approach: modified merge sort tracks greater counts using indices
greater_counts = [0] * len(a)
smaller_count = [0] * len(a)

def merge_sort_count(indexed_arr):
    if len(indexed_arr) <= 1:
        return indexed_arr

    mid = len(indexed_arr) // 2
    left_sorted = merge_sort_count(indexed_arr[:mid])
    right_sorted = merge_sort_count(indexed_arr[mid:])

    merged = []
    i = j = 0

    while i < len(left_sorted) and j < len(right_sorted):
        if left_sorted[i][0] < right_sorted[j][0]:
            greater_counts[left_sorted[i][1]] += len(right_sorted) - j
            merged.append(left_sorted[i])
            i += 1
        else:
            smaller_count[right_sorted[j][1]] += len(left_sorted) - i
            merged.append(right_sorted[j])
            j += 1

    merged.extend(left_sorted[i:])
    merged.extend(right_sorted[j:])
    return merged

indexed = [(val, idx) for idx, val in enumerate(a)]
merge_sort_count(indexed)
print(greater_counts)
print(smaller_count)

# Count smaller and greater across full array using sorted order and Counter
def count_smaller_greater(arr):
    count = Counter(arr)
    sorted_unique = sorted(count)
    smaller, greater = {}, {}
    n = len(arr)
    running = 0
    for val in sorted_unique:
        smaller[val] = running
        greater[val] = n - running - count[val]
        running += count[val]
    return smaller, greater

a = [2, 4, 1, 0, 7, 9, 10, 10]
smaller, greater = count_smaller_greater(a)
print(sorted(Counter(a)))
print(smaller)
print(greater)
