def min_fixed_window_sum(values, window_size):
    if len(values) < window_size:
        return None

    window_sum = sum(values[:window_size])
    best_sum = window_sum
    for right_index in range(window_size, len(values)):
        window_sum += values[right_index] - values[right_index - window_size]
        best_sum = min(best_sum, window_sum)
    return best_sum


def max_fixed_window_product(values, window_size):
    if len(values) < window_size:
        return None

    current_product = 1
    for value in values[:window_size]:
        current_product *= value

    best_product = current_product
    for right_index in range(window_size, len(values)):
        current_product = current_product // values[right_index - window_size] * values[right_index]
        best_product = max(best_product, current_product)
    return best_product


numbers = [2, 1, 5, 1, 3, 2]
window_size = 3
print(min_fixed_window_sum(numbers, window_size))
print(max_fixed_window_product(numbers, window_size))
