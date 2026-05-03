def normalize_date_to_short(date_str):
    date_str = date_str.strip()

    if "-" in date_str and len(date_str) >= 8 and date_str[:4].isdigit():
        year, month, day = date_str.split("-")
        return f"{int(month)}/{int(day)}/{year[2:]}"

    if "/" in date_str:
        parts = date_str.split("/")
        month, day, year = parts[0], parts[1], parts[2].strip()
        year_short = year[2:] if len(year) == 4 else year
        return f"{int(month)}/{int(day)}/{year_short}"

    return date_str
