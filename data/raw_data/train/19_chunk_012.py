def count_all_directions(a):
    n = len(a)
    before_greater = [0] * n
    before_smaller = [0] * n
    after_greater = [0] * n
    after_smaller = [0] * n

    arr = [(val, idx) for idx, val in enumerate(a)]

    # ---- After counts (standard merge sort) ----
    def merge_sort_after(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = merge_sort_after(arr[:mid])
        right = merge_sort_after(arr[mid:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i][0] < right[j][0]:
                after_greater[left[i][1]] += len(right) - j
                merged.append(left[i])
                i += 1
            elif left[i][0] > right[j][0]:
                after_smaller[left[i][1]] += len(right) - j
                merged.append(left[i])
                i += 1
            else:
                merged.append(left[i])
                i += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    merge_sort_after(arr)

    # ---- Before counts (process reversed array) ----
    arr_rev = [(val, idx) for idx, val in enumerate(a[::-1])]
    def merge_sort_before(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = merge_sort_before(arr[:mid])
        right = merge_sort_before(arr[mid:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i][0] <= right[j][0]:
                # left[:i] are smaller than right[j]
                before_smaller[n - 1 - right[j][1]] += i
                merged.append(right[j])
                j += 1
            else:
                # left[i:] are greater than right[j]
                before_greater[n - 1 - right[j][1]] += len(left) - i
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    merge_sort_before(arr_rev)

    return before_greater, before_smaller, after_greater, after_smaller
