def kadane_1d(values):
    current_sum = 0
    best_sum = float('-inf')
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


def max_sum_rectangle(matrix):
    row_count = len(matrix)
    column_count = len(matrix[0])
    best_sum = float('-inf')
    best_top = best_bottom = best_left = best_right = 0

    for left_column in range(column_count):
        compressed_rows = [0] * row_count
        for right_column in range(left_column, column_count):
            for row in range(row_count):
                compressed_rows[row] += matrix[row][right_column]
            current_sum, top, bottom = kadane_1d(compressed_rows)
            if current_sum > best_sum:
                best_sum = current_sum
                best_top, best_bottom = top, bottom
                best_left, best_right = left_column, right_column
    return best_sum, best_top, best_bottom, best_left, best_right


def max_product_subarray(values):
    min_product = values[0]
    max_product = values[0]
    best_product = values[0]

    for value in values[1:]:
        candidate_max = max(value, value * min_product, value * max_product)
        min_product = min(value, value * min_product, value * max_product)
        max_product = candidate_max
        best_product = max(best_product, max_product)
    return best_product


matrix = [[1, 2, -1, -4, -20], [-8, -3, 4, 2, 1], [3, 8, 10, 1, 3], [-4, -1, 1, 7, -6]]
best_sum, top, bottom, left, right = max_sum_rectangle(matrix)
print(best_sum)
for row_index in range(top, bottom + 1):
    print(matrix[row_index][left:right + 1])

numbers = [8, -1, 3, 4]
print('final_product is =', max_product_subarray(numbers))
