import os
import re
from pathlib import Path

from tika import parser


JUNK_LINE_PATTERN = re.compile(
    r"""
    ^\s*\d+(?:\.\d+)*\s+.+?\.{2,}\s*\d+\s*$ |
    ^[\|\s oO]+$ |
    ^\s*[A-Z]{2}\s*$ |
    ^\s*FIGURE\s+\d+ |
    ^(?:[-+]?\d+(\.\d+)?\s+){2,}[-+]?\d+(\.\d+)?\s*$
    """,
    re.IGNORECASE | re.VERBOSE,
)
DUPLICATE_FRAGMENT_PATTERN = re.compile(r"^(.+)\s+\1$")
CAMEL_CASE_PATTERN = re.compile(r"([a-z])([A-Z])")


def normalize_raw_pdf_text(raw_text):
    text = raw_text.replace("\r", "\n")
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = CAMEL_CASE_PATTERN.sub(r"\1 \2", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def should_skip_line(line, last_line):
    alpha_only = re.sub(r"[^A-Za-z\s]", " ", line)
    alpha_only = re.sub(r"\s+", " ", alpha_only).strip()

    if JUNK_LINE_PATTERN.match(line):
        return True, alpha_only
    if alpha_only == last_line:
        return True, alpha_only
    if DUPLICATE_FRAGMENT_PATTERN.match(alpha_only):
        return True, alpha_only
    if len(line) < 20:
        return True, alpha_only

    return False, alpha_only


def clean_text(raw_text):
    text = normalize_raw_pdf_text(raw_text)
    lines = [line for line in text.split("\n") if line.strip()]

    cleaned_lines = []
    last_kept = None
    index = 0

    while index < len(lines):
        line = lines[index].strip()

        if not re.search(r"[.?!;:]$", line) and index + 1 < len(lines):
            line = f"{line} {lines[index + 1].strip()}"
            index += 2
        else:
            index += 1

        skip_line, alpha_only = should_skip_line(line, last_kept)
        if skip_line:
            continue

        cleaned_lines.append(alpha_only)
        last_kept = alpha_only

    return "\n".join(cleaned_lines)


def append_pdf_text(pdf_path, output_path):
    raw_text = parser.from_file(str(pdf_path)).get("content", "") or ""
    cleaned = clean_text(raw_text)

    with open(output_path, "a", encoding="utf-8") as file:
        file.write(cleaned + "\n")


def reset_output_files(train_output, validation_output):
    Path(train_output).parent.mkdir(parents=True, exist_ok=True)
    Path(validation_output).parent.mkdir(parents=True, exist_ok=True)

    Path(train_output).write_text("", encoding="utf-8")
    Path(validation_output).write_text("", encoding="utf-8")


if __name__ == "__main__":
    train_output = "data\\corpus\\Final_Train_Text.txt"
    validation_output = "data\\corpus\\Final_Val_Text.txt"
    reset_output_files(train_output, validation_output)

    file_index = 1
    while True:
        if file_index > 10:
            pdf_path = Path("data\\raw_pdf") / f"{file_index}.pdf"
            output_path = validation_output
        else:
            pdf_path = Path("E:/Projects/Seq2Seq/data/raw_pdf") / f"{file_index}.pdf"
            output_path = train_output

        if not os.path.exists(pdf_path):
            break

        append_pdf_text(pdf_path, output_path)
        file_index += 1
