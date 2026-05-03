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

