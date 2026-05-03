def items_in_stock(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items in stock.

    :param record_file_name: Name of the record file.
    :return: nested dictionary
    """
    # dress color , # gender , # size , # quantity (negative sold, positive inventory)
    f= open(record_file_name,'r')
    stack = []
    for i in f:
        stack.append(i.strip().split(','))

    # coverting the list by clubing the columns adn caliculating the count 
    category_sold = {}
    for i in stack:
        # no condition os >0 or <0 used as total sum will be left over
        category = i[0]+'_'+i[1].replace(' ','')+'_'+i[2].replace(' ','')
        category_sold[category] = category_sold.get(category,0) + int(i[3]) 

    # split the columns back to normal and create the dictionary 

    sizes_sold = {}
    for key , value in category_sold.items() :
        if value > 0: # to only pic the items which are in stock
            category_split = key.split('_')
            # if the value exist add to it, if not will create new dict using get default
            sizes_sold[category_split[0]] = sizes_sold.get(category_split[0],{})
            sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1],{})
            sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2],0) + value

    f.close()
    return sizes_sold
