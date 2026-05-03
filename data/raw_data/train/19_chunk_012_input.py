def count_all_directions(values):
    n = len(values)
    before_greater = [0] * n
    before_smaller = [0] * n
    after_greater = [0] * n
    after_smaller = [0] * n

    indexed_values = [(value, index) for index, value in enumerate(values)]

    def merge_sort_after(items):
        if len(items) <= 1:
            return items
        middle = len(items) // 2
        left = merge_sort_after(items[:middle])
        right = merge_sort_after(items[middle:])
        merged = []
        left_index = 0
        right_index = 0

        while left_index < len(left) and right_index < len(right):
            if left[left_index][0] < right[right_index][0]:
                after_greater[left[left_index][1]] += len(right) - right_index
                merged.append(left[left_index])
                left_index += 1
            elif left[left_index][0] > right[right_index][0]:
                after_smaller[left[left_index][1]] += len(right) - right_index
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(left[left_index])
                left_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    def merge_sort_before(items):
        if len(items) <= 1:
            return items
        middle = len(items) // 2
        left = merge_sort_before(items[:middle])
        right = merge_sort_before(items[middle:])
        merged = []
        left_index = 0
        right_index = 0

        while left_index < len(left) and right_index < len(right):
            if left[left_index][0] <= right[right_index][0]:
                before_smaller[n - 1 - right[right_index][1]] += left_index
                merged.append(right[right_index])
                right_index += 1
            else:
                before_greater[n - 1 - right[right_index][1]] += len(left) - left_index
                merged.append(right[right_index])
                right_index += 1
        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    merge_sort_after(indexed_values)
    reversed_indexed_values = [(value, index) for index, value in enumerate(values[::-1])]
    merge_sort_before(reversed_indexed_values)
    return before_greater, before_smaller, after_greater, after_smaller
