def compute_bootstrap_confidence_intervals():
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=df_train[df_cv_top.index]).set(yscale='log')
    plt.title('Box plot of 13 top CV')
    plt.show()
    print(df_train['class'].value_counts())
    print()
    print('1 is positive, 0 is negative')
    print(df_test['class'].value_counts())
    print()
    print('1 is positive, 0 is negative')
    RFC = RandomForestClassifier(bootstrap=True, oob_score=True)
    x_train = df_train.iloc[:, 1:]
    y_train = df_train.iloc[:, 0]
    x_test = df_test.iloc[:, 1:]
    y_test = df_test.iloc[:, 0]
    RFC.fit(x_train, y_train)
    y_train_pred = RFC.predict(x_train)
    y_test_pred = RFC.predict(x_test)
    print('OOB_Score is =', RFC.oob_score_)


compute_bootstrap_confidence_intervals()
