def max_subarray_with_indexes(values):
    current_sum = 0
    best_sum = values[0]
    left_pointer = 0
    best_left = 0
    best_right = 0

    for right_pointer, value in enumerate(values):
        current_sum += value
        if current_sum > best_sum:
            best_sum = current_sum
            best_left = left_pointer
            best_right = right_pointer
        if current_sum < 0:
            current_sum = 0
            left_pointer = right_pointer + 1
    return best_sum, best_left, best_right


def min_subarray_with_indexes(values):
    current_sum = 0
    best_sum = values[0]
    left_pointer = 0
    best_left = 0
    best_right = 0

    for right_pointer, value in enumerate(values):
        current_sum += value
        if current_sum < best_sum:
            best_sum = current_sum
            best_left = left_pointer
            best_right = right_pointer
        if current_sum > 0:
            current_sum = 0
            left_pointer = right_pointer + 1
    return best_sum, best_left, best_right


numbers = [8, -1, 3, 4]
max_sum, max_left, max_right = max_subarray_with_indexes(numbers)
min_sum, min_left, min_right = min_subarray_with_indexes(numbers)

print('Maximum sum of contiguos sub array is', max_sum)
print('subarray is', numbers[max_left:max_right + 1])
print('Minimum sum of contiguos sub array is', min_sum)
print('subarray is', numbers[min_left:min_right + 1])

total_sum = sum(numbers)
circular_sum = total_sum - min_sum
if total_sum == min_sum:
    print(numbers[max_left:max_right])
elif max_sum > circular_sum:
    print(numbers[max_left:max_right + 1])
else:
    print(numbers[:min_left] + numbers[min_right + 1:])
