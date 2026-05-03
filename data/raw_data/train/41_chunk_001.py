def make_date_short(date_str):
    # converting the date into short M/D/YY format for the assignment
    date_str = date_str.strip()
    
    if "-" in date_str and len(date_str)>=8 and date_str[0:4].isdigit():
        # handles YYYY-MM-DD format
        parts = date_str.split("-")
        short = str(int(parts[1])) + "/" + str(int(parts[2])) + "/" + parts[0][2:]
        return short
    
    if "/" in date_str:
        # handles M/D/YYYY or M/D/YY format
        parts = date_str.split("/")
        y = parts[2].strip()
        y_short = y[2:] if len(y)==4 else y
        short = str(int(parts[0])) + "/" + str(int(parts[1])) + "/" + y_short
        return short
    
    return date_str
