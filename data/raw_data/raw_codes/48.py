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


def plot_monthly_spend():
    """
    Plots the monthly spend over time.
    The plot is saved as "monthly_spend.png".

    Tips:
    1. Call the `monthly_spending_by_category` function to get the processed DataFrame.
    2. Use the `plt.plot` function to plot the data. DO NOT CHANGE THE LINES ALREADY WRITTEN.
    3. Ground truth image is available in the `tests/cases` folder. Check the image if you fail the automated tests.
    
    """
    df_1 = monthly_spending_by_category()

    
    #### DO NOT CHANGE THIS LINE  ####
    plt.figure(figsize=(12, 6))
    ##################################

    # Your Codes: Call `plt.plot` to plot the data
    # plt.plot(...)
    plt.plot(df_1['Month'], df_1.iloc[:,1:].sum(axis=1))
    plt.scatter(df_1['Month'],df_1.iloc[:,1:].sum(axis=1))

    
    #### DO NOT CHANGE THE LINES BELOW ####
    plt.title("Monthly Total Spend Over Time")
    plt.savefig("monthly_spend.png")
    plt.close()
    ########################################


def plot_unit_price_trends():
    """
    Plots the unit price scatter plots.
    The plot is saved as "unit_price_trends.png".

    Tips:
    1. Write codes to process the data.
    2. Use the `sns.lmplot` function to plot the data.
       - The `x` argument is the month, `y` argument is the unit price, and `hue` argument is the category.
       - Set the `legend_out` argument to True. (This will place the legend outside the plot.)
       - Set the `seed` argument to 2025. (Otherwise, you will fail the automated tests.)
    3. Ground truth image is available in the `tests/cases` folder. Check the image if you fail the automated tests.
    """
    # Your Codes: process the data
    df = pd.read_csv("spend_analysis_dataset.csv")
    df['Month'] = pd.to_datetime(df['PurchaseDate']).dt.month

    #### DO NOT CHANGE THIS LINE  ####
    plt.figure(figsize=(12, 6))
    ##################################

    # Your Codes: Call `sns.lmplot` to plot the data
    # sns.lmplot(
    #    ...
    #    legend_out=True,
    #    seed=2025
    #)
    
    sns.lmplot(data=df, x='Month', y='UnitPrice', hue='Category', seed=2025, legend_out=True)


    #### DO NOT CHANGE THE LINES BELOW ####
    plt.savefig("unit_price_trends.png")
    plt.close()
    ########################################

