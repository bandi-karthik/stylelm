def linear_search_all_indexes(values, target):
    for index, value in enumerate(values):
        if value == target:
            print(index)


def recursive_binary_search(values, target):
    if not values:
        return False

    middle = len(values) // 2
    if values[middle] == target:
        return True
    if target < values[middle]:
        return recursive_binary_search(values[:middle], target)
    return recursive_binary_search(values[middle + 1:], target)


def iterative_binary_search(values, target):
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return True
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def matrix_binary_search(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])
    left = 0
    right = rows * cols - 1

    while left <= right:
        middle = (left + right) // 2
        row = middle // cols
        col = middle % cols
        value = matrix[row][col]
        if value == target:
            return True
        if value < target:
            left = middle + 1
        else:
            right = middle - 1
    return False


linear_search_all_indexes([1, 4, 5, 2, 6, 7, 8, 5], 5)
print('Found' if recursive_binary_search([2, 4, 5, 6, 8, 9, 13, 15], 5) else 'Not Found')
print(iterative_binary_search([-1, 0, 3, 5, 9, 12], 20))
print(matrix_binary_search([[1, 3]], 3))
