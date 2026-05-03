from typing import List, Set, Dict, Optional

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
        time_cal = i['datetime'][:10].replace('-', '') + '.' + i['datetime'][12:].replace(':', '')
        if st_date is None:
            value_counts[i['url']] = value_counts.get(i['url'], 0) + 1
        elif float(time_cal) > int(st_date.replace('-', '')):
            value_counts[i['url']] = value_counts.get(i['url'], 0) + 1
    return value_counts

def items_sold(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items sold. 

    :param record_file_name: Name of the record file.
    :return: nested dictionary
    """
    file_obj = open(record_file_name, 'r')
    stack = []
    for i in file_obj:
        stack.append(i.strip().split(','))
    print(stack)
    category_sold = {}
    for i in stack:
        if int(i[3]) < 0:
            category = i[0] + '_' + i[1].replace(' ', '') + '_' + i[2].replace(' ', '')
            category_sold[category] = category_sold.get(category, 0) + int(i[3]) * -1
    sizes_sold = {}
    for key, value in category_sold.items():
        category_split = key.split('_')
        sizes_sold[category_split[0]] = sizes_sold.get(category_split[0], {})
        sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1], {})
        sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2], 0) + value
    file_obj.close()
    return sizes_sold

def items_ordered(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items ordered.

    :param record_file_name: Name of the record file.
    :return: nested dictionary
    """
    file_obj = open(record_file_name, 'r')
    stack = []
    for i in file_obj:
        stack.append(i.strip().split(','))
    category_sold = {}
    for i in stack:
        if int(i[3]) > 0:
            category = i[0] + '_' + i[1].replace(' ', '') + '_' + i[2].replace(' ', '')
            category_sold[category] = category_sold.get(category, 0) + int(i[3])
    sizes_sold = {}
    for key, value in category_sold.items():
        category_split = key.split('_')
        sizes_sold[category_split[0]] = sizes_sold.get(category_split[0], {})
        sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1], {})
        sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2], 0) + value
    file_obj.close()
    return sizes_sold

def items_in_stock(record_file_name: str) -> Dict[str, Dict[str, Dict[str, int]]]:
    """
    Given a record file name, return a dictionary with the count of items in stock.

    :param record_file_name: Name of the record file.
    :return: nested dictionary
    """
    file_obj = open(record_file_name, 'r')
    stack = []
    for i in file_obj:
        stack.append(i.strip().split(','))
    category_sold = {}
    for i in stack:
        category = i[0] + '_' + i[1].replace(' ', '') + '_' + i[2].replace(' ', '')
        category_sold[category] = category_sold.get(category, 0) + int(i[3])
    sizes_sold = {}
    for key, value in category_sold.items():
        if value > 0:
            category_split = key.split('_')
            sizes_sold[category_split[0]] = sizes_sold.get(category_split[0], {})
            sizes_sold[category_split[0]][category_split[1]] = sizes_sold[category_split[0]].get(category_split[1], {})
            sizes_sold[category_split[0]][category_split[1]][category_split[2]] = sizes_sold[category_split[0]][category_split[1]].get(category_split[2], 0) + value
    file_obj.close()
    return sizes_sold
