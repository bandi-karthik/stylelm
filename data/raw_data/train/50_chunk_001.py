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
