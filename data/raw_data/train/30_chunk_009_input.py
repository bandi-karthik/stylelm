def random_train_test_split(dataframe, train_fraction=0.7):
    number_of_rows = len(dataframe)
    train_size = int(number_of_rows * train_fraction)
    train_indexes = np.random.choice(number_of_rows, train_size, replace=False)
    train_dataframe = dataframe.iloc[train_indexes].reset_index(drop=True)
    test_dataframe = dataframe.loc[~dataframe.index.isin(train_indexes)].reset_index(drop=True)
    return train_dataframe, test_dataframe


def mse_for_model(model, dataframe, feature_columns):
    predictions = model.predict(dataframe[feature_columns])
    return mse(dataframe.PE, predictions)


df_train, df_test = random_train_test_split(df_inter2)
print(df_inter2.shape)
print(df_train.shape)
print(df_test.shape)

base_features = ['const', 'AT', 'V', 'AP', 'RH']
base_train = LR.add_constant(df_train[['AT', 'V', 'AP', 'RH']])
model_full = LR.OLS(df_train['PE'], base_train).fit()
print(model_full.summary())

full_train_features = LR.add_constant(df_train[['AT', 'V', 'AP', 'RH']])
full_test_features = LR.add_constant(df_test[['AT', 'V', 'AP', 'RH']])
MSE_full_train = mse(df_train.PE, model_full.predict(full_train_features))
MSE_full_test = mse(df_test.PE, model_full.predict(full_test_features))
print('Full model MSE using train data (70%) =', MSE_full_train)
print('Full model MSE using test data (30%) =', MSE_full_test)

model_degree2 = LR.OLS(df_train.PE, LR.add_constant(df_train.loc[:, df_train.columns != 'PE'])).fit()
print(model_degree2.summary())
significant_terms = [term for term, p_value in model_degree2.pvalues.items() if float(f'{p_value:.3f}') < 0.05]
in_significant = [term for term in model_degree2.params.index if term not in significant_terms]
model_removed = LR.OLS(df_train.PE, LR.add_constant(df_train[significant_terms])).fit()
print(model_removed.summary())

sig_pe_pred_train = model_removed.predict(LR.add_constant(df_train[significant_terms]))
sig_pe_pred_test = model_removed.predict(LR.add_constant(df_test[significant_terms]))
MSE_sig_train = mse(df_train.PE, sig_pe_pred_train)
MSE_sig_test = mse(df_test.PE, sig_pe_pred_test)
print('inter_quad model (after removing insignificant variable) MSE using train data (70%) =', MSE_sig_train)
print('inter_quad model (after removing insignificant variable) MSE using test data (30%) =', MSE_sig_test)
MSE_summary = pd.DataFrame({'Model type': ['Plain features', 'with interaction & quadratic'], 'Train MSE': [MSE_full_train, MSE_sig_train], 'Test MSE': [MSE_full_test, MSE_sig_test]})
MSE_summary
