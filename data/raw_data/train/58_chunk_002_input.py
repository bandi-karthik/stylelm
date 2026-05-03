import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def monthly_spending_by_category() -> pd.DataFrame:
    raise NotImplementedError


def plot_monthly_spend() -> None:
    """Save a line plot of total monthly spend."""
    monthly_spend = monthly_spending_by_category()
    total_spend = monthly_spend.drop(columns=["Month"]).sum(axis=1)

    plt.figure(figsize=(12, 6))
    plt.plot(monthly_spend["Month"], total_spend)
    plt.scatter(monthly_spend["Month"], total_spend)
    plt.title("Monthly Total Spend Over Time")
    plt.savefig("monthly_spend.png")
    plt.close()


def prepare_unit_price_trend_data() -> pd.DataFrame:
    spend_data = pd.read_csv("spend_analysis_dataset.csv")
    spend_data["Month"] = pd.to_datetime(spend_data["PurchaseDate"]).dt.month
    return spend_data


def plot_unit_price_trends() -> None:
    """Save category-colored unit price trend scatter plots."""
    trend_data = prepare_unit_price_trend_data()

    plt.figure(figsize=(12, 6))
    sns.lmplot(
        data=trend_data,
        x="Month",
        y="UnitPrice",
        hue="Category",
        legend_out=True,
        seed=2025,
    )
    plt.savefig("unit_price_trends.png")
    plt.close()
