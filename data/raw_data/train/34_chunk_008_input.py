def evaluate_l1_multiclass_logistic_regression():
    print('Misclassification Rate of test set =', round(1 - accuracy_score(y_test_balance, y_test_pred_balance), 7))
    print('OOB Error for RFC =', 1 - RFC_balance.oob_score_)
    print('Test set Error =', 1 - accuracy_score(y_test_balance, y_test_pred_balance))
    x_train_normal = df_train.iloc[:, 1:]
    y_train_normal = df_train.iloc[:, 0]
    x_test_normal = df_test.iloc[:, 1:]
    y_test_normal = df_test.iloc[:, 0]


evaluate_l1_multiclass_logistic_regression()
