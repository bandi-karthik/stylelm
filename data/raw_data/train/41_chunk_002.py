def clean_line(line):
    # splitting raw ta feng line and extracting the 3 columns we need
    # cols[0] = TRANSACTION_DT, cols[1] = CUSTOMER_ID, cols[5] = PRODUCT_ID
    cols = [x.strip().strip('"') for x in line.split(",")]
    
    date_part = make_date_short(cols[0])
    cust_id = cols[1]
    
    # using int(float()) because product ids can have leading zeros
    # and excel sometimes exports them as floats like "4710199010372.0"
    try:
        prod_id = str(int(float(cols[5])))
    except ValueError:
        prod_id = cols[5]
    
    combined = date_part + "-" + cust_id
    return (combined, prod_id)

def clean_line_preprocessed(line):
    # for files already in DATE-CUSTOMER_ID, PRODUCT_ID format
    cols = [x.strip().strip('"') for x in line.split(",")]
    try:
        prod_id = str(int(float(cols[1])))
    except ValueError:
        prod_id = cols[1]
    return (cols[0], prod_id)
