def smallest_subarray_with_sum_at_least(values, required_sum):
    window_sum = 0
    start = 0
    best_length = float('inf')
    best_start = 0
    best_end = 0

    for end, value in enumerate(values):
        window_sum += value
        while window_sum >= required_sum:
            current_length = end - start + 1
            if current_length < best_length:
                best_length = current_length
                best_start = start
                best_end = end
            window_sum -= values[start]
            start += 1
    return best_length, best_start, best_end


def largest_subarray_with_sum_limit(values, limit):
    window_sum = 0
    start = 0
    best_length = 0
    best_start = 0
    best_end = 0

    for end, value in enumerate(values):
        window_sum += value
        while window_sum > limit:
            window_sum -= values[start]
            start += 1
        current_length = end - start + 1
        if current_length > best_length:
            best_length = current_length
            best_start = start
            best_end = end
    return best_length, best_start, best_end


numbers = [2, 1, 5, 2, 3, 2]
print(smallest_subarray_with_sum_at_least(numbers, 7))
print(largest_subarray_with_sum_limit(numbers, 7))
