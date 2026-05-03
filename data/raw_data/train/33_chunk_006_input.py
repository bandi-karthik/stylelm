def train_crime_regression_models():
    req_columns = list(df_cv_high.index)
    a = 0
    plt.figure(figsize=(15, 20))
    for i in req_columns:
        plt.subplot(6, 2, a + 1)
        a = a + 1
        sns.boxplot(df_training, x=df_training[i])
    plt.show()
    df_training.shape
    x = df_training.iloc[:, :122]
    y = df_training.iloc[:, 122:]
    x_test = df_testing.iloc[:, :122]
    y_test = df_testing.iloc[:, 122:]
    linear_model = LR().fit(x, y)
    y_pred = linear_model.predict(x_test)
    print('Test Error using least squares =', mse(y_test, y_pred))
    ridge_model = RidgeCV(cv=5).fit(x, y)
    ridge_pred = ridge_model.predict(x_test)
    print('Best reg value alpha for ridge = ', ridge_model.alpha_)
    print('Test Error using Ridge = ', mse(y_test, ridge_pred))
    lasso_model = LassoCV(max_iter=1500, cv=5).fit(x, y['ViolentCrimesPerPop'])
    lasso_pred = lasso_model.predict(x_test)
    print('Best reg value alpha for lasso = ', lasso_model.alpha_)
    print('Test Error using lasso = ', mse(y_test, lasso_pred))
    print()
    print('Features left from lasso ')
    print(list(x.columns[list(lasso_model.coef_ != 0)]))
    left_over1 = list(x.columns[list(lasso_model.coef_ != 0)])
    print('Total Features left =', len(left_over1))
    s = StandardScaler()
    x_train_scale = s.fit_transform(x)
    x_test_scale = s.transform(x_test)
    lasso_model_scale = LassoCV(max_iter=1500, cv=5).fit(x_train_scale, y['ViolentCrimesPerPop'])
    lasso_scale_pred = lasso_model_scale.predict(x_test_scale)
    print('Best reg value alpha for lasso = ', lasso_model_scale.alpha_)
    print('Test error from lasso after standardised =', mse(y_test, lasso_scale_pred))
    print()
    print('Features left from lasso after standardizing')
    print(list(x.columns[list(lasso_model_scale.coef_ != 0)]))
    left_over2 = list(x.columns[list(lasso_model_scale.coef_ != 0)])
    print('Total Features left =', len(left_over2))


train_crime_regression_models()
