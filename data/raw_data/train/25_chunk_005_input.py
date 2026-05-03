def find_min_in_reverse_rotated_array(numbers):
    left = 0
    right = len(numbers) - 1
    while left < right:
        middle = (left + right) // 2
        if numbers[middle] < numbers[right]:
            right = middle
        else:
            left = middle + 1
    return numbers[left]


def find_max_in_reverse_rotated_array(numbers):
    left = 0
    right = len(numbers) - 1
    while left < right:
        middle = (left + right) // 2
        if numbers[middle] > numbers[right]:
            right = middle
        else:
            left = middle + 1
    return numbers[left]


def search_rotated_sorted_array(numbers, target):
    left = 0
    right = len(numbers) - 1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            return middle

        if numbers[left] <= numbers[middle]:
            if numbers[left] <= target < numbers[middle]:
                right = middle - 1
            else:
                left = middle + 1
        else:
            if numbers[middle] < target <= numbers[right]:
                left = middle + 1
            else:
                right = middle - 1
    return -1
