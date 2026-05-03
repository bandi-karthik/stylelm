from typing import Dict, Iterable, List


InventorySummary = Dict[str, Dict[str, Dict[str, int]]]


def read_inventory_records(record_file_name: str) -> List[List[str]]:
    with open(record_file_name, "r") as record_file:
        return [line.strip().split(",") for line in record_file]


def build_item_key(record: List[str]) -> str:
    color, gender, size = record[0], record[1].replace(" ", ""), record[2].replace(" ", "")
    return f"{color}_{gender}_{size}"


def aggregate_records(records: Iterable[List[str]], quantity_filter) -> Dict[str, int]:
    totals = {}

    for record in records:
        quantity = int(record[3])
        if quantity_filter(quantity):
            item_key = build_item_key(record)
            totals[item_key] = totals.get(item_key, 0) + abs(quantity)

    return totals


def convert_flat_counts_to_nested(counts: Dict[str, int]) -> InventorySummary:
    nested_counts = {}

    for item_key, quantity in counts.items():
        color, gender, size = item_key.split("_")
        nested_counts.setdefault(color, {})
        nested_counts[color].setdefault(gender, {})
        nested_counts[color][gender][size] = nested_counts[color][gender].get(size, 0) + quantity

    return nested_counts


def items_sold(record_file_name: str) -> InventorySummary:
    records = read_inventory_records(record_file_name)
    sold_counts = aggregate_records(records, lambda quantity: quantity < 0)
    return convert_flat_counts_to_nested(sold_counts)


def items_ordered(record_file_name: str) -> InventorySummary:
    records = read_inventory_records(record_file_name)
    ordered_counts = aggregate_records(records, lambda quantity: quantity > 0)
    return convert_flat_counts_to_nested(ordered_counts)
