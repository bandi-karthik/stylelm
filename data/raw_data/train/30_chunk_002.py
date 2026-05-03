# using describe and converting it into dataframe.

df_desc = pd.DataFrame(df.describe())

df_desc

#dropping the std,count values as I dont need it 

df_desc.drop(index=['std','count'],inplace=True)

# renaming 50% to median and 25%, 75%

df_desc.rename(index= {'50%':'median', '25%':'first_quartile','75%':'third_quartile'},inplace=True)

df_desc

# adding interquartile range to the dataframe

location_of_25 = df_desc.index.get_loc('first_quartile')
location_75 = df_desc.index.get_loc('third_quartile')

df_desc.loc['IQR'] = df_desc.iloc[location_75] - df_desc.iloc[location_of_25]

df_desc

# adding range to the dataframe

location_of_max = df_desc.index.get_loc('max')
location_of_min = df_desc.index.get_loc('min')

df_desc.loc['range'] = df_desc.iloc[location_of_max] - df_desc.iloc[location_of_min]

df_desc

df.columns[:]

# PE is the dependent variable and rest are independent variables

#storing coefficents from individual linear regression further use
coefficents_reg = {}
