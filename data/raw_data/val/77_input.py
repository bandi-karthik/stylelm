def is_palindrome_sentence(sentence: str) -> bool:
    sentence = sentence.strip().replace(' ', '')
    b = ''
    for i in range(len(sentence) - 1, -1, -1):
        b = b + sentence[i]
    if sentence == b:
        return True
    else:
        return False

def count_characters(s: str, success: str) -> int:
    without_duplicate_a = ''
    for i in success:
        if i not in without_duplicate_a:
            without_duplicate_a = without_duplicate_a + i
    total_count = 0
    for i in without_duplicate_a:
        total_count = total_count + s.count(i)
    return total_count

def remove_consecutive_duplicates(s: str) -> str:
    cur_char = s[0]
    final_string = ''
    for i in range(1, len(s)):
        if s[i] != cur_char:
            final_string = final_string + cur_char
            cur_char = s[i]
    final_string = final_string + cur_char
    return final_string
