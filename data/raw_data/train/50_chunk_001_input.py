from typing import Dict, List, Optional, Set
from datetime import datetime


def all_visited_webs(browsing_history: List[Dict[str, str]]) -> Set[str]:
    """Return the unique URLs that appear in the browsing history."""
    return {record["url"] for record in browsing_history}


def parse_history_datetime(record: Dict[str, str]) -> datetime:
    timestamp = record.get("datetime") or record.get("timestamp")
    return datetime.strptime(timestamp[:16], "%Y-%m-%d %H:%M")


def visits_times_after_date(
    browsing_history: List[Dict[str, str]],
    st_date: Optional[str]
) -> Dict[str, int]:
    """Count visits for every URL after the optional start date."""
    start_date = None
    if st_date is not None:
        start_date = datetime.strptime(st_date, "%Y-%m-%d")

    visit_counts = {}

    for record in browsing_history:
        visit_time = parse_history_datetime(record)
        if start_date is None or visit_time > start_date:
            url = record["url"]
            visit_counts[url] = visit_counts.get(url, 0) + 1

    return visit_counts
