def find_min_in_rotated_array(numbers):
    left = 0
    right = len(numbers) - 1
    while left < right:
        middle = (left + right) // 2
        if numbers[middle] > numbers[right]:
            left = middle + 1
        else:
            right = middle
    return numbers[left]


def find_max_in_rotated_array(numbers):
    left = 0
    right = len(numbers) - 1
    while left < right:
        middle = (left + right + 1) // 2
        if numbers[middle] >= numbers[left]:
            left = middle
        else:
            right = middle - 1
    return numbers[left]


numbers = [3, 4, 5, 1, 2]
print(find_min_in_rotated_array(numbers))
records = [(4, 'A', 0), (2, 'B', 8), (4, 'C', 6)]
records.sort(key=lambda row: row[2])
print(records)
