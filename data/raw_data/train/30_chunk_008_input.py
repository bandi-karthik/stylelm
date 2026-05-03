def add_pairwise_interactions(dataframe, target_column='PE'):
    interaction_dataframe = copy.deepcopy(dataframe)
    feature_columns = list(interaction_dataframe.columns)
    feature_columns.remove(target_column)

    possible_interactions = [list(pair) for pair in itertools.combinations(feature_columns, 2)]
    print(possible_interactions)

    for feature_pair in possible_interactions:
        column_name = '_'.join(feature_pair) + '_interaction'
        interaction_dataframe[column_name] = interaction_dataframe[feature_pair[0]] * interaction_dataframe[feature_pair[1]]
    return interaction_dataframe


def add_squared_terms(dataframe, feature_columns):
    squared_dataframe = copy.deepcopy(dataframe)
    for feature_name in feature_columns:
        squared_dataframe[f'{feature_name}^2'] = df[feature_name] * df[feature_name]
    return squared_dataframe


df_inter = add_pairwise_interactions(df)
print(df_inter.head())
interaction_independent = LR.add_constant(df_inter.loc[:, df_inter.columns != 'PE'])
model_interaction = LR.OLS(df_inter.PE, interaction_independent).fit()
print(model_interaction.summary())

df_inter2 = add_squared_terms(df_inter, ['AT', 'V', 'AP', 'RH'])
print(df_inter2.head(2))
