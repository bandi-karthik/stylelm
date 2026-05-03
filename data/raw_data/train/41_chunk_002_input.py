def safe_product_id(raw):
    try:
        return str(int(float(raw)))
    except ValueError:
        return raw


def parse_raw_tafeng_row(line):
    cols = [col.strip().strip('"') for col in line.split(",")]
    date_key = normalize_date_to_short(cols[0])
    customer_id = cols[1]
    product_id = safe_product_id(cols[5])
    basket_key = f"{date_key}-{customer_id}"
    return basket_key, product_id


def parse_preprocessed_row(line):
    cols = [col.strip().strip('"') for col in line.split(",")]
    product_id = safe_product_id(cols[1])
    return cols[0], product_id
