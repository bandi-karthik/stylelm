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

    rdd = sp.textFile(input_file)
    header = rdd.first()
    header_cols = header.strip().split(",")
    num_cols = len(header_cols)
    
    if num_cols > 2:
        data = rdd.filter(lambda x:x!=header).map(clean_line)
    else:
        data = rdd.filter(lambda x:x!=header).map(clean_line_preprocessed)
    
    basket_rdd = data.groupByKey().map(lambda x:list(set(x[1]))).filter(lambda x: len(x) > filter_thresh)
    basket_rdd.persist()
    total_bask = basket_rdd.count()
