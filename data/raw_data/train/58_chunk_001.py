import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def monthly_spending_by_category() -> pd.DataFrame:
    """
    Returns a DataFrame with monthly spending by category.
    The DataFrame has the following columns:
    - Month: in yyyy-mm format
    - ...: category name, i.e. "Furniture"

    Tips:
    1. Use the `pd.to_datetime` function to convert the "PurchaseDate" column to datetime format.
    2. Use the `aggfunc="sum"` argument in the `pivot_table` function to sum the values.
    3. Call the `reset_index` method on the pivot table. 
    """
    df = pd.read_csv("spend_analysis_dataset.csv")
    df['Month'] = pd.to_datetime(df['PurchaseDate']).dt.to_period('M')

    df_1 = df.groupby(['Month','Category'])['TotalCost'].sum().reset_index()
    df_1 = df_1.pivot(index="Month", columns="Category", values="TotalCost")
    df_1 = df_1.fillna(0)       
    df_1 = df_1.reset_index()
    df_1 = df_1.rename_axis(None, axis=1)
    df_1['Month'] = df_1['Month'].astype(str)
    return df_1

def unit_prices_from_suppliers() -> pd.DataFrame:
    """
    Returns a DataFrame with unit prices from suppliers.
    The DataFrame has the following columns:
    - ItemName: item name
    - ...: supplier name, i.e. "Supplier A"

    Tips:
    1. Use `aggfunc="mean"` argument in the `pivot_table` function to calculate the mean of the unit prices.
    2. Call the `reset_index` method on the pivot table.
    """
    df = pd.read_csv("spend_analysis_dataset.csv")
    df_1 = df.groupby(["ItemName", "Supplier"])["UnitPrice"].mean().reset_index()
    df_1 = df_1.pivot(index="ItemName", columns="Supplier", values="UnitPrice")
    df_1 = df_1.fillna(0)       
    df_1 = df_1.reset_index()
    df_1 = df_1.rename_axis(None, axis=1)

    return df_1
