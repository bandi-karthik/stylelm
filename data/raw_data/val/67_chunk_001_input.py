import os
import re
from tika import parser

TABLE_OF_CONTENTS_PATTERN = r"^\s*\d+(?:\.\d+)*\s+.+?\.{2,}\s*\d+\s*$"
BAR_PATTERN = r"^[\|\s oO]+$"
SHORT_CAPS_PATTERN = r"^\s*[A-Z]{2}\s*$"
FIGURE_PATTERN = r"^\s*FIGURE\s+\d+"
NUMBER_ROW_PATTERN = r"^(?:[-+]?\d+(\.\d+)?\s+){2,}[-+]?\d+(\.\d+)?\s*$"

junk = re.compile("|".join([TABLE_OF_CONTENTS_PATTERN, BAR_PATTERN, SHORT_CAPS_PATTERN, FIGURE_PATTERN, NUMBER_ROW_PATTERN]), re.IGNORECASE)
duplicate_fragment = re.compile(r"^(.+)\s+\1$")
camel_split = re.compile(r"([a-z])([A-Z])")


def clean_text(raw_text):
    normalized_text = raw_text.replace("\r", "\n")
    normalized_text = re.sub(r"(\w)-\n(\w)", r"\1\2", normalized_text)
    normalized_text = camel_split.sub(r"\1 \2", normalized_text)
    normalized_text = re.sub(r"\n{3,}", "\n\n", normalized_text)

    non_empty_lines = [line for line in normalized_text.split("\n") if line.strip()]
    cleaned_lines = []
    last_line = None
    index = 0
    while index < len(non_empty_lines):
        current_line = non_empty_lines[index]
        if junk.match(current_line):
            index += 1
            continue
        if not re.search(r"[.?!;:]$", current_line) and index + 1 < len(non_empty_lines):
            current_line = f"{current_line.strip()} {non_empty_lines[index + 1].strip()}"
            index += 2
        else:
            index += 1

        alphabetic_line = re.sub(r"[^A-Za-z\s]", " ", current_line)
        alphabetic_line = re.sub(r"\s+", " ", alphabetic_line).strip()
        if alphabetic_line == last_line or duplicate_fragment.match(alphabetic_line) or len(current_line) < 20:
            continue
        cleaned_lines.append(alphabetic_line)
        last_line = alphabetic_line
    return "\n".join(cleaned_lines)
