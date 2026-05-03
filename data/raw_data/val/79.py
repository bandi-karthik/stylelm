from typing import List, Set, Dict, Optional

# ---------------------- Question 1 ----------------------#
def all_visited_webs(browsing_history: List[Dict[str, str]]) -> Set[str]:
    """
    Given a list of dictionaries representing browsing history, return a set of all visited websites.

    :param browsing_history: List of dictionaries with 'url' and 'timestamp' keys.
    :return: Set of all visited websites.
    """
    distinct_url = []
    for i in browsing_history:
        distinct_url.append(i['url'])
    return set(distinct_url)


def visits_times_after_date(browsing_history: List[Dict[str, str]], st_date: Optional[str]) -> Dict[str, int]:
    """
    Given a list of dictionaries representing browsing history and a start date, return a dictionary with the count of
    visits for each website after the given date.

    :param browsing_history: List of dictionaries with 'url' and 'timestamp' keys.
    :param st_date: Start date in 'YYYY-MM-DD' format.
    :return: Dictionary with website URLs as keys and visit counts as values.
    """

    value_counts = dict()
    for i in browsing_history:
        time_cal = (i['datetime'][:10]).replace('-','')+ '.' +(i['datetime'][12:]).replace(':','')
        if st_date is None:
            value_counts[i['url']] = value_counts.get(i['url'],0)+1
        elif float(time_cal)> int(st_date.replace('-','')):
            value_counts[i['url']] = value_counts.get(i['url'],0)+1
    return value_counts


# ---------------------- Question 2 ----------------------#
def items_sold(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items sold. 

    :param record_file_name: Name of the record file.
    :return: nested dictionary
    """
    # dress color , # gender , # size , # quantity (negative sold, positive inventory)
    f= open(record_file_name,'r')
    stack = []
    for i in f:
        stack.append(i.strip().split(','))
    print(stack)
    # coverting the list by clubing the columns adn caliculating the count 
    category_sold = {}
    for i in stack:
        # less than 0 to take the sold ones
        if int(i[3])<0:
            category = i[0]+'_'+i[1].replace(' ','')+'_'+i[2].replace(' ','')
            category_sold[category] = category_sold.get(category,0) + int(i[3])*-1 # to make the count positive multiplying with -1 

    # split the columns back to normal and create the dictionary 

    sizes_sold = {}
    for key , value in category_sold.items() :
        category_split = key.split('_')
        # if the value exist add to it, if not will create new dict using get default
        sizes_sold[category_split[0]] = sizes_sold.get(category_split[0],{})
        sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1],{})
        sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2],0) + value
    f.close()  
    return sizes_sold


def items_ordered(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items ordered.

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
        # greater than 0 will to take the ordered ones
        if int(i[3])>0:
            category = i[0]+'_'+i[1].replace(' ','')+'_'+i[2].replace(' ','')
            category_sold[category] = category_sold.get(category,0) + int(i[3])  

    # split the columns back to normal and create the dictionary 

    sizes_sold = {}
    for key , value in category_sold.items() :
        category_split = key.split('_')
        # if the value exist add to it, if not will create new dict using get default 
        sizes_sold[category_split[0]] = sizes_sold.get(category_split[0],{})
        sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1],{})
        sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2],0) + value

    f.close()
    return sizes_sold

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
