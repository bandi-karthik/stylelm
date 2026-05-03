def longest_substring_with_k_distinct(text, max_distinct):
    frequencies = {}
    start = 0
    best_length = 0

    for end, character in enumerate(text):
        frequencies[character] = frequencies.get(character, 0) + 1
        while len(frequencies) > max_distinct:
            left_character = text[start]
            frequencies[left_character] -= 1
            if frequencies[left_character] == 0:
                del frequencies[left_character]
            start += 1
        best_length = max(best_length, end - start + 1)
    return best_length


def longest_substring_without_repeat(text):
    seen = {}
    start = 0
    best_start = 0
    best_end = 0
    best_length = 0

    for end, character in enumerate(text):
        while character in seen:
            del seen[text[start]]
            start += 1
        seen[character] = 1
        current_length = end - start + 1
        if current_length > best_length:
            best_length = current_length
            best_start = start
            best_end = end
    return best_length, best_start, best_end


def longest_repeating_run(text):
    previous_character = ''
    current_count = 0
    best_count = 0
    for character in text:
        if character == previous_character:
            current_count += 1
        else:
            current_count = 1
            previous_character = character
        best_count = max(best_count, current_count)
    return best_count, previous_character


print(longest_substring_with_k_distinct('araaci', 2))
print(longest_substring_without_repeat('abcabcbb'))
print(longest_repeating_run('aabbbcccc'))
