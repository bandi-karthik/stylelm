from datetime import datetime
import re


DATETIME_PATTERN = re.compile(r"(\d{4})/(\d{2})/(\d{2}) (\d{2}):(\d{2})")


def parse_datetime_parts(match: tuple[str, str, str, str, str]) -> datetime:
    year, month, day, hour, minute = map(int, match)
    return datetime(year, month, day, hour, minute)


def is_legal_datetime(date_time: str) -> bool:
    """Validate a datetime range in yyyy/mm/dd hh:mm - yyyy/mm/dd hh:mm format."""
    matches = DATETIME_PATTERN.findall(date_time.lower())

    if len(matches) != 2:
        return False

    try:
        start_time = parse_datetime_parts(matches[0])
        end_time = parse_datetime_parts(matches[1])
    except ValueError:
        return False

    return end_time > start_time
