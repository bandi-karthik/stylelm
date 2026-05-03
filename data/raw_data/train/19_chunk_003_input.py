def max_fixed_window_sum(values, window_size, target_sum=None):
    if len(values) < window_size:
        return None

    window_sum = sum(values[:window_size])
    best_sum = window_sum
    if target_sum is not None and window_sum == target_sum:
        print('found')

    for right_index in range(window_size, len(values)):
        window_sum += values[right_index] - values[right_index - window_size]
        best_sum = max(best_sum, window_sum)

        if target_sum is not None and window_sum == target_sum:
            print('found')
            print('array is ', values[right_index - window_size + 1:right_index + 1])
    return best_sum


arr = [2, 1, 5, 1, 3, 2]
k = 3
print(max_fixed_window_sum(arr, k, target_sum=7))
