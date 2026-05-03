def get_online_state_population() -> pd.DataFrame:
    """
    Returns a DataFrame containing the online state population data.

    The DataFrame should have the following columns:
    - 'state_code': A string representing the state abbreviation (e.g., 'CA', 'TX')
    - 'population': An integer representing the population of the state

    Returns:
        A pandas DataFrame containing the online state population data.
    """
    df = pd.read_html('https://en.wikipedia.org/wiki/List_of_U.S._states_and_territories_by_population',header=1)
    df = df[0]
    df['population'] = df.iloc[:,2:3] # taking population
    df['state_code'] = df.iloc[:,0] # taking state 
    df = df[['state_code','population']]

    def states(x):
        states = {'California': 'CA','Texas': 'TX','Florida': 'FL','New York': 'NY',
        'Pennsylvania': 'PA','Illinois': 'IL','Ohio': 'OH','Georgia': 'GA','North Carolina': 'NC',
        'Michigan': 'MI','New Jersey': 'NJ','Virginia': 'VA','Washington': 'WA',
        'Arizona': 'AZ','Tennessee': 'TN','Massachusetts': 'MA','Indiana': 'IN',
        'Maryland': 'MD','Missouri': 'MO','Wisconsin': 'WI','Colorado': 'CO',
        'Minnesota': 'MN','South Carolina': 'SC','Alabama': 'AL','Louisiana': 'LA',
        'Kentucky': 'KY','Oregon': 'OR','Oklahoma': 'OK','Connecticut': 'CT','Utah': 'UT',
        'Nevada': 'NV','Iowa': 'IA','Puerto Rico': 'PR','Arkansas': 'AR','Kansas': 'KS','Mississippi': 'MS',
        'New Mexico': 'NM','Nebraska': 'NE','Idaho': 'ID',
        'West Virginia': 'WV','Hawaii': 'HI','New Hampshire': 'NH','Maine': 'ME',
        'Montana': 'MT','Rhode Island': 'RI',
        'Delaware': 'DE','South Dakota': 'SD','North Dakota': 'ND','Alaska': 'AK','District of Columbia': 'DC',
        'Vermont': 'VT','Wyoming': 'WY','Guam[11]': 'GU','U.S. Virgin Islands[12]': 'VI','American Samoa[13]': 'AS','Northern Mariana Islands[14]': 'MP'}

        try:
            return states[x] 
        except:
            return np.nan # if the state is not preset , return nan
            
    df['state_code'] = df['state_code'].apply(lambda x: states(x) if x else x)
    df.dropna(inplace=True) # droping nan values
    df = df.sort_values(by='population', ascending=False) # desciding

    return df


def compute_legislator_to_population_ratio() -> pd.DataFrame:
    """
    Computes the ratio of legislators to the population for each state.

    The DataFrame should have the following columns:
    - 'state_code': A string representing the state abbreviation (e.g., 'CA', 'TX')
    - 'legislators_count': An integer representing the number of legislators in the state
    - 'population': An integer representing the population of the state
    - 'ratio': A float representing the ratio of legislators to population

    Returns:
        A pandas DataFrame containing the legislator to population ratio.
    """
    df = get_online_state_population()
    df_leg = pd.read_csv('legislators.csv')
    df_leg['legislator_count'] = df_leg.groupby('state')['state'].transform('count')
    df_combined = pd.merge(left = df_leg , right = df, left_on = 'state', right_on ='state_code', how ='inner')
    df_combined['ratio'] = df_combined['legislator_count']/df_combined['population']
    df_combined = df_combined[['population', 'state_code', 'ratio', 'legislator_count']] #seleting required columns only
    df_combined = df_combined.drop_duplicates() # removing the same extra rows , formed during the merge
    df_combined = df_combined.reset_index(drop=True) # setting the ndex
    df_combined= df_combined.sort_values(by='ratio',ascending=True)

    return df_combined

