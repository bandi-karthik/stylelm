def split_train_test_by_class(dataframe):
    normal_rows = dataframe[dataframe['class'] == 0]
    abnormal_rows = dataframe[dataframe['class'] == 1]
    train_data = pd.concat([normal_rows.iloc[:70], abnormal_rows.iloc[:140]], axis=0).reset_index(drop=True)
    test_data = pd.concat([normal_rows.iloc[70:], abnormal_rows.iloc[140:]], axis=0).reset_index(drop=True)
    return train_data, test_data


def split_features_and_target(dataframe):
    features = dataframe.iloc[:, 0:6]
    labels = dataframe.iloc[:, 6]
    return features, labels


df_g = df.groupby('class')[['pelvic_incidence', 'pelvic_tilt']].mean()
df_train, df_test = split_train_test_by_class(df)
print(df_train.shape)
print(df_test.shape)
print(df_train.head())
print(df_test.head())

x_train, y_train = split_features_and_target(df_train)
x_test, y_test = split_features_and_target(df_test)
y_train
x_test
y_test
