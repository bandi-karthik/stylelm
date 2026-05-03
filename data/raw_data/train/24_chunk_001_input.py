def max_container_area(heights):
    left = 0
    right = len(heights) - 1
    best_area = 0

    while left < right:
        width = right - left
        current_height = min(heights[left], heights[right])
        best_area = max(best_area, width * current_height)

        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return best_area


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


height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
print(max_container_area(height))

nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
print(search_rotated_sorted_array(nums, target))
