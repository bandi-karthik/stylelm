def normalize_sentence(sentence: str) -> str:
    """Remove spaces around the sentence so it can be checked as a palindrome."""
    return sentence.strip().replace(" ", "")


def is_palindrome_sentence(sentence: str) -> bool:
    cleaned_sentence = normalize_sentence(sentence)
    return cleaned_sentence == cleaned_sentence[::-1]


def count_characters(s: str, a: str) -> int:
    """Count characters in s that appear in a, while ignoring duplicate characters in a."""
    unique_targets = set(a)
    total = 0

    for character in unique_targets:
        total += s.count(character)

    return total


def remove_consecutive_duplicates(s: str) -> str:
    """Collapse each run of repeated adjacent characters into one character."""
    if not s:
        return ""

    result = [s[0]]
    for character in s[1:]:
        if character != result[-1]:
            result.append(character)

    return "".join(result)


# print(is_palindrome_sentence("al a"))
# print(count_characters("abandon", "aeiouaa"))
# print(remove_consecutive_duplicates("helloo wooorld"))
