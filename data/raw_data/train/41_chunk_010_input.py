def shorten_date(date_str):
    s = date_str.strip()
    if "-" in s and s[:4].isdigit():
        y, m, d = s.split("-")
        return f"{int(m)}/{int(d)}/{y[2:]}"
    if "/" in s:
        parts = s.split("/")
        yr = parts[2].strip()
        return f"{int(parts[0])}/{int(parts[1])}/{yr[2:] if len(yr) == 4 else yr}"
    return s


def extract_basket_key_product(line):
    cols = [c.strip().strip('"') for c in line.split(",")]
    date = shorten_date(cols[0])
    key = f"{date}-{cols[1]}"
    try:
        prod = str(int(float(cols[5])))
    except ValueError:
        prod = cols[5]
    return key, prod
