import csv
import json
import os
from pathlib import Path
from datetime import datetime


def read_transactions(input_folder):
    input_folder = Path(input_folder)
    transactions = []
    rejected = []

    if not input_folder.exists():
        return transactions, rejected

    files = sorted(input_folder.glob("*.csv"))

    for file_path in files:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row_number, row in enumerate(reader, start=2):
                transaction = normalize_transaction(row)

                if transaction is None:
                    rejected.append({
                        "file": str(file_path),
                        "row_number": row_number,
                        "row": row
                    })
                    continue

                transactions.append(transaction)

    return transactions, rejected


def normalize_transaction(row):
    if not isinstance(row, dict):
        return None

    transaction_id = str(row.get("transaction_id", "")).strip()
    account_id = str(row.get("account_id", "")).strip()
    category = str(row.get("category", "uncategorized")).strip().lower()
    transaction_type = str(row.get("type", "")).strip().lower()
    date_value = str(row.get("date", "")).strip()

    if not transaction_id or not account_id:
        return None

    if transaction_type not in {"credit", "debit"}:
        return None

    try:
        amount = float(row.get("amount", 0))
    except (TypeError, ValueError):
        return None

    parsed_date = parse_date(date_value)

    if parsed_date is None:
        return None

    return {
        "transaction_id": transaction_id,
        "account_id": account_id,
        "category": category or "uncategorized",
        "type": transaction_type,
        "amount": amount,
        "date": parsed_date
    }


def parse_date(value):
    if not value:
        return None

    formats = [
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%Y-%m-%d %H:%M:%S"
    ]

    for date_format in formats:
        try:
            return datetime.strptime(value, date_format)
        except ValueError:
            continue

    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def get_account_balances(transactions):
    balances = {}

    for transaction in transactions:
        account_id = transaction["account_id"]

        if account_id not in balances:
            balances[account_id] = 0.0

        if transaction["type"] == "credit":
            balances[account_id] += transaction["amount"]
        else:
            balances[account_id] -= transaction["amount"]

    return balances


def get_category_totals(transactions):
    totals = {}

    for transaction in transactions:
        category = transaction["category"]

        if category not in totals:
            totals[category] = {
                "credit": 0.0,
                "debit": 0.0,
                "count": 0
            }

        totals[category]["count"] += 1

        if transaction["type"] == "credit":
            totals[category]["credit"] += transaction["amount"]
        else:
            totals[category]["debit"] += transaction["amount"]

    return totals


def find_large_transactions(transactions, threshold):
    large_transactions = []

    for transaction in transactions:
        if transaction["amount"] >= threshold:
            large_transactions.append(transaction)

    large_transactions.sort(
        key=lambda item: item["amount"],
        reverse=True
    )

    return large_transactions


def get_monthly_summary(transactions):
    monthly = {}

    for transaction in transactions:
        month_key = transaction["date"].strftime("%Y-%m")

        if month_key not in monthly:
            monthly[month_key] = {
                "credit": 0.0,
                "debit": 0.0,
                "net": 0.0,
                "transactions": 0
            }

        monthly[month_key]["transactions"] += 1

        if transaction["type"] == "credit":
            monthly[month_key]["credit"] += transaction["amount"]
            monthly[month_key]["net"] += transaction["amount"]
        else:
            monthly[month_key]["debit"] += transaction["amount"]
            monthly[month_key]["net"] -= transaction["amount"]

    return monthly


def serialize_transaction(transaction):
    return {
        "transaction_id": transaction["transaction_id"],
        "account_id": transaction["account_id"],
        "category": transaction["category"],
        "type": transaction["type"],
        "amount": round(transaction["amount"], 2),
        "date": transaction["date"].strftime("%Y-%m-%d")
    }


def write_json(output_path, data):
    output_path = Path(output_path)

    if not output_path.parent.exists():
        output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def write_balance_csv(output_path, balances):
    output_path = Path(output_path)

    if not output_path.parent.exists():
        output_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []

    for account_id, balance in balances.items():
        rows.append({
            "account_id": account_id,
            "balance": round(balance, 2)
        })

    rows.sort(key=lambda row: row["account_id"])

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["account_id", "balance"])
        writer.writeheader()

        for row in rows:
            writer.writerow(row)


def build_finance_report(input_folder, output_folder, large_transaction_limit):
    transactions, rejected = read_transactions(input_folder)

    balances = get_account_balances(transactions)
    category_totals = get_category_totals(transactions)
    large_transactions = find_large_transactions(
        transactions,
        large_transaction_limit
    )
    monthly_summary = get_monthly_summary(transactions)

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_transactions": len(transactions),
        "rejected_rows": len(rejected),
        "account_count": len(balances),
        "large_transaction_limit": large_transaction_limit,
        "category_totals": category_totals,
        "monthly_summary": monthly_summary
    }

    output_folder = Path(output_folder)

    write_json(output_folder / "summary.json", report)
    write_json(
        output_folder / "large_transactions.json",
        [serialize_transaction(item) for item in large_transactions]
    )
    write_json(output_folder / "rejected_rows.json", rejected)
    write_balance_csv(output_folder / "balances.csv", balances)

    return report


def print_report(report):
    print("Generated finance report")
    print("Total transactions:", report["total_transactions"])
    print("Rejected rows:", report["rejected_rows"])
    print("Accounts:", report["account_count"])
    print("Large transaction limit:", report["large_transaction_limit"])


if __name__ == "__main__":
    input_folder = os.environ.get("TRANSACTION_INPUT_FOLDER", "transactions")
    output_folder = os.environ.get("TRANSACTION_OUTPUT_FOLDER", "finance_reports")

    try:
        large_transaction_limit = float(
            os.environ.get("LARGE_TRANSACTION_LIMIT", "5000")
        )
    except ValueError:
        large_transaction_limit = 5000.0

    final_report = build_finance_report(
        input_folder=input_folder,
        output_folder=output_folder,
        large_transaction_limit=large_transaction_limit
    )

    print_report(final_report)