def bubble_sort(values):
    values = values[:]
    for pass_index in range(len(values) - 1):
        swapped = False
        for index in range(len(values) - pass_index - 1):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            print('already sorted')
            break
    return values


def selection_sort(values):
    values = values[:]
    for start_index in range(len(values) - 1):
        minimum_index = start_index
        for search_index in range(start_index + 1, len(values)):
            if values[search_index] < values[minimum_index]:
                minimum_index = search_index
        values[start_index], values[minimum_index] = values[minimum_index], values[start_index]
    return values


def insertion_sort(values):
    values = values[:]
    for index in range(1, len(values)):
        current_value = values[index]
        previous_index = index - 1
        while previous_index >= 0 and values[previous_index] > current_value:
            values[previous_index + 1] = values[previous_index]
            previous_index -= 1
        values[previous_index + 1] = current_value
    return values


print(bubble_sort([3, 7, 9, 11, 12]))
print(selection_sort([7, 12, 9, 11, 3, 1]))
print(insertion_sort([7, 12, 9, 11, 3, 1]))
