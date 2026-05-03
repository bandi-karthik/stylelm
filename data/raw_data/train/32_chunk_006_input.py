def run_recursive_feature_selection():
    df_bending_2.label_class = df_bending_2.apply(lambda x: 1 if x.label_class in ['bending1', 'bending2'] else 0, axis=1)
    features_split2 = []
    for i in df_bending_2.iloc[:, 1:len(df_bending_2.columns) - 2]:
        if int(i[i.index('_') + 1:]) in time_series and i[:i.index('_')] in time_features:
            features_split2.append(i)
    print(features_split2)
    print()
    df_bending_train_2 = df_bending_2[df_bending_2['test_train'] == 'train']
    df_bending_train_2.reset_index(drop=True, inplace=True)
    df_bending_train_2
    plt.figure(figsize=(17, 8))
    features_split_label = features_split2 + ['label_class']
    sns.pairplot(df_bending_train_2[features_split_label], x_vars=df_bending_train_2[features_split2], y_vars=df_bending_train_2[features_split2], hue='label_class', palette={1: 'green', 0: 'pink'})
    plt.show()

    def breaks_20(p):
        l_p_values = {}
        l_cv_scores = {}
        for l in range(p, p + 1):
            df_time_features_range = split_data(l)
            df_time_features_range = df_time_features_range[df_time_features_range['test_train'] == 'train']
            df_time_features_range.reset_index(drop=True, inplace=True)
            df_time_features_range['label_class'] = df_time_features_range.apply(lambda x: 1 if x.label_class in ['bending1', 'bending2'] else 0, axis=1)
            features_range = []
            for i in df_time_features_range.iloc[:, 0:len(df_time_features_range.columns) - 2]:
                features_range.append(i)
            features_range = features_range + ['label_class']
            x = df_time_features_range[features_range[:len(features_range) - 1]]
            y = df_time_features_range['label_class']
            s = StandardScaler()
            x_scale = s.fit_transform(x)
            cv_required = 5
            folds = SKFold(cv_required, shuffle=True, random_state=69)
            model = LR(max_iter=1000, solver='lbfgs', C=10000000000.0)
            eliminate = RFECV(estimator=model, step=1, cv=folds, scoring='accuracy')
            eliminate.fit(x_scale, y)
            parameters_count = len(x.columns[eliminate.support_])
            accuracy_scores = float(round(np.max(eliminate.cv_results_['mean_test_score']), 4))
            print('l = ' + str(l) + ' , ' + 'parameters = ' + str(parameters_count) + ' , ' + 'CV_accuracy_score = ' + str(accuracy_scores))
            l_p_values[l] = list(x.columns[eliminate.support_])
            l_cv_scores[l] = accuracy_scores
        return (model, x_scale, y, l_p_values[l], s)
    for i in range(1, 21):
        breaks_20(i)


run_recursive_feature_selection()
