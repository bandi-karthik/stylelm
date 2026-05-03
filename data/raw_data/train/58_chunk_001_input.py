import pandas as pd


DATA_FILE = "spend_analysis_dataset.csv"


def load_spend_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


def monthly_spending_by_category() -> pd.DataFrame:
    """Return total spending by month, with each category as its own column."""
    spend_data = load_spend_data()
    spend_data["Month"] = pd.to_datetime(spend_data["PurchaseDate"]).dt.to_period("M").astype(str)

    monthly_spend = spend_data.pivot_table(
        index="Month",
        columns="Category",
        values="TotalCost",
        aggfunc="sum",
        fill_value=0,
    )

    return monthly_spend.reset_index().rename_axis(None, axis=1)


def unit_prices_from_suppliers() -> pd.DataFrame:
    """Return average item unit prices by supplier."""
    spend_data = load_spend_data()

    supplier_prices = spend_data.pivot_table(
        index="ItemName",
        columns="Supplier",
        values="UnitPrice",
        aggfunc="mean",
        fill_value=0,
    )

    return supplier_prices.reset_index().rename_axis(None, axis=1)
