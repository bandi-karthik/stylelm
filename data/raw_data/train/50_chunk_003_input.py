from typing import Dict, List


InventorySummary = Dict[str, Dict[str, Dict[str, int]]]


def parse_inventory_file(record_file_name: str) -> List[List[str]]:
    with open(record_file_name, "r") as record_file:
        return [line.strip().split(",") for line in record_file]


def add_nested_quantity(summary: InventorySummary, color: str, gender: str, size: str, quantity: int) -> None:
    summary.setdefault(color, {})
    summary[color].setdefault(gender, {})
    summary[color][gender][size] = summary[color][gender].get(size, 0) + quantity


def items_in_stock(record_file_name: str) -> InventorySummary:
    """Return only the item/color/gender/size combinations that still have positive stock."""
    net_counts = {}

    for record in parse_inventory_file(record_file_name):
        color = record[0]
        gender = record[1].replace(" ", "")
        size = record[2].replace(" ", "")
        key = (color, gender, size)
        net_counts[key] = net_counts.get(key, 0) + int(record[3])

    stock_summary = {}
    for (color, gender, size), quantity in net_counts.items():
        if quantity > 0:
            add_nested_quantity(stock_summary, color, gender, size, quantity)

    return stock_summary
