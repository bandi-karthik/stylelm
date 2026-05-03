from collections import Counter


def count_anagram_windows(text, pattern):
    window_size = len(pattern)
    if len(text) < window_size:
        return 0

    pattern_counter = Counter(pattern)
    current_window = text[:window_size]
    match_count = 0

    if Counter(current_window) == pattern_counter:
        print(current_window)
        match_count += 1

    for right_index in range(window_size, len(text)):
        current_window = current_window[1:] + text[right_index]
        if Counter(current_window) == pattern_counter:
            print(current_window)
            match_count += 1
    return match_count


def count_distinct_values_per_window(values, window_size):
    frequencies = {}
    result = []

    for value in values[:window_size]:
        frequencies[value] = frequencies.get(value, 0) + 1
    result.append(len(frequencies))

    for right_index in range(window_size, len(values)):
        outgoing_value = values[right_index - window_size]
        frequencies[outgoing_value] -= 1
        if frequencies[outgoing_value] == 0:
            del frequencies[outgoing_value]

        incoming_value = values[right_index]
        frequencies[incoming_value] = frequencies.get(incoming_value, 0) + 1
        result.append(len(frequencies))
    return result


print(count_anagram_windows('anagram', 'ana'))
print(count_distinct_values_per_window([1, 2, 2, 3, 4, 5, 6, 8, 7, 9], 3))
