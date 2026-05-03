from typing import List


ALLOWED_SPECIAL_CHARACTERS = {"-", ",", "@", "_"}


def split_variable_name(name: str) -> tuple[List[str], List[str], List[str]]:
    letters = [char for char in name if char.isalpha()]
    digits = [char for char in name if char.isdigit()]
    special_characters = [char for char in name if char in ALLOWED_SPECIAL_CHARACTERS]
    return letters, digits, special_characters


def has_valid_special_character_positions(name: str) -> bool:
    if not name:
        return False

    if name[0] in ALLOWED_SPECIAL_CHARACTERS or name[-1] in ALLOWED_SPECIAL_CHARACTERS:
        return False

    digit_count = sum(char.isdigit() for char in name)
    first_invalid_special_index = len(name) - digit_count

    for index, character in enumerate(name):
        if character in ALLOWED_SPECIAL_CHARACTERS and index >= first_invalid_special_index:
            return False

    return True


def is_valid_variable(name: str) -> bool:
    """Validate a variable name using the assignment's ordering rules."""
    name = name.lower()
    letters, digits, special_characters = split_variable_name(name)

    if special_characters and not has_valid_special_character_positions(name):
        return False

    if letters and digits:
        first_digit_index = min(name.index(digit) for digit in digits)
        for letter in letters:
            if name.index(letter) >= first_digit_index:
                return False

    return True
