def is_legal_datetime(date_time: str) -> bool:
    """
    Checks if the given date-time string follows the correct format 'yyyy/mm/dd hh:mm - yyyy/mm/dd hh:mm'.
    
    Returns:
        True if the format is correct and the end time is after the start time.
        False otherwise.
    """
    date_time= date_time.lower()

    # getting info
    numbers = re.findall(r'(\d+)/(\d+)/(\d+) (\d+):(\d+)',date_time)

    int_numbers = []
    answer = True 
    #print(numbers)
    for i in numbers:
        if len(i[0]) != 4 or len(i[1]) != 2 or int(i[1])>12 or len(i[2]) !=2 or len(i[3]) !=2 or len(i[4]) !=2:
            answer = False
            break
        if i[1] == '02' and int(i[2])>28:
            answer = False
        if int(i[3]) >= 24 or int(i[4]) >= 60:
            answer = False
        int_numbers.append(tuple(map(int,i)))
    
    #print(int_numbers)

    if len(int_numbers)>1:
        if (int_numbers[1] <= int_numbers[0]) or (len(int_numbers)>2): # checking if the end time is max
            answer = False
        
    if len(numbers)==0:
        answer=False
    for i in numbers:
        if (int(i[0]) % 4 == 0 and (int(i[0]) % 100 != 0 or int(i[0]) % 400 == 0)) and (i[1] == '02' and int(i[2])>28): # leap year
            answer=True
        # else:
        #     answer=False


    return answer

#print(is_legal_datetime('1999/12/27 23:00 - 1999/12/28 23:59'))
