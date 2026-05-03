def build_descriptive_summary(dataframe):
    summary = pd.DataFrame(dataframe.describe())
    summary.drop(index=['std', 'count'], inplace=True)
    summary.rename(index={'50%': 'median', '25%': 'first_quartile', '75%': 'third_quartile'}, inplace=True)
    summary.loc['IQR'] = summary.loc['third_quartile'] - summary.loc['first_quartile']
    summary.loc['range'] = summary.loc['max'] - summary.loc['min']
    return summary


df_desc = build_descriptive_summary(df)
print(df_desc)
print(df.columns[:])
coefficents_reg = {}
