def create_plots():
    df_time_features = split_data(1)
    df_bending = copy.deepcopy(df_time_features)
    df_bending.label_class = df_bending.apply(lambda x: 1 if x.label_class in ['bending1', 'bending2'] else 0, axis=1)
    df_bending.head()
    time_features = ['mean', 'median', 'std']
    features_3 = []
    for i in df_bending.iloc[:, 0:len(df_bending.columns) - 2]:
        if int(i[i.index('_') + 1:]) in time_series and i[:i.index('_')] in time_features:
            features_3.append(i)
    print(features_3)
    df_bending_train = df_bending[df_bending['test_train'] == 'train']
    df_bending_train.reset_index(drop=True, inplace=True)
    df_bending_train
    plt.figure(figsize=(17, 8))
    features_3_label = features_3 + ['label_class']
    sns.pairplot(df_bending_train[features_3_label], x_vars=df_bending_train[features_3], y_vars=df_bending_train[features_3], hue='label_class', palette={1: 'green', 0: 'pink'})
    plt.show()
    df_time_features_2 = split_data(2)
    df_bending_2 = copy.deepcopy(df_time_features_2)


create_plots()
