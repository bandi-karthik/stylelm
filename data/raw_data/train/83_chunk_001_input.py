from typing import List

# Bubble sort with early exit if already sorted
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            print('already sorted')
            break
    return arr

print(bubble_sort([3, 7, 9, 11, 12]))

# Selection sort: find minimum in unsorted portion and swap into position
def selection_sort(arr):
    for i in range(len(arr) - 1):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

print(selection_sort([7, 12, 9, 11, 3, 1]))

# Insertion sort: shift elements right to insert current element in sorted position
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

print(insertion_sort([7, 12, 9, 11, 3, 1]))

# Quick sort: pick last element as pivot, partition around it
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr.pop()
    smaller = [x for x in arr if x < pivot]
    larger = [x for x in arr if x >= pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(larger)

print(quick_sort([7, 12, 9, 11, 3, 1]))

# Counting sort: count occurrences, reconstruct array
def counting_sort(arr):
    counts = [0] * (max(arr) + 1)
    for val in arr:
        counts[val] += 1
    result = []
    for val, cnt in enumerate(counts):
        result.extend([val] * cnt)
    return result

print(counting_sort([7, 12, 9, 11, 3, 1]))

# Merge sort: divide and conquer, merge sorted halves
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

print(merge_sort([7, 12, 9, 11, 3, 1]))

# Linear search: scan for all occurrences
def linear_search(arr, target):
    return [i for i, val in enumerate(arr) if val == target]

for idx in linear_search([1, 4, 5, 2, 6, 7, 8, 5], 5):
    print(idx)

# Recursive binary search
def binary_search_recursive(arr, target):
    if not arr:
        return False
    mid = len(arr) // 2
    if arr[mid] == target:
        return True
    if target < arr[mid]:
        return binary_search_recursive(arr[:mid], target)
    return binary_search_recursive(arr[mid + 1:], target)

print('Found' if binary_search_recursive([2, 4, 5, 6, 8, 9, 13, 15], 5) else 'Not Found')

# Iterative binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(binary_search([-1, 0, 3, 5, 9, 12], 20))

# Binary search on a sorted 2D matrix (treat as flat array)
def search_matrix(matrix, target):
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1
    while left <= right:
        mid = (left + right) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        elif val < target:
            left = mid + 1
        else:
            right = mid - 1
    return False

print(search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3))
print(search_matrix([[1, 3]], 3))

# Find minimum in rotated sorted ascending array
def find_min_rotated(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]

print(find_min_rotated([3, 4, 5, 1, 2]))

# Timsort demo: sort by third element
arr = [(4, 'A', 0), (2, 'B', 8), (4, 'C', 6)]
arr.sort(key=lambda x: x[2])
print(arr)

# Min/max in rotated ascending sorted array
def find_min(nums: List[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]

def find_max(nums: List[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right + 1) // 2
        if nums[mid] >= nums[left]:
            left = mid
        else:
            right = mid - 1
    return nums[left]

# Min/max in rotated descending sorted array
def find_min_reverse(nums: List[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[right]:
            right = mid
        else:
            left = mid + 1
    return nums[left]

def find_max_reverse(nums: List[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            right = mid
        else:
            left = mid + 1
    return nums[left]

# Search in rotated sorted array
def search_rotated_full(nums: List[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
