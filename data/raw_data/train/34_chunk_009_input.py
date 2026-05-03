def xgb_class(x_train, y_train, x_test, y_test):
    xgb_accuracy = []
    xgb_lasso = []
    for i in [i for i in np.logspace(-1, 1, 50)]:
        xgb_1 = XGBC(objective='binary:logistic', alpha=i, random_state=42)
        skf = StratifiedKFold(shuffle=True, n_splits=5, random_state=42)
        cross_xgb = cross_validate(xgb_1, x_train, y_train, cv=skf, scoring='accuracy')
        xgb_accuracy.append(np.mean(cross_xgb['test_score']))
        xgb_lasso.append(i)
    best_alpha = xgb_lasso[np.argmax(xgb_accuracy)]
    print('best accuracy of cross validation =', xgb_accuracy[np.argmax(xgb_accuracy)])
    print('Best alpha values = ', best_alpha)
    xgb = XGBC(objective='binary:logistic', alpha=best_alpha, random_state=42).fit(x_train, y_train)
    print()
    print('---------- Training Results -------------')
    print()
    y_train_pred = xgb.predict(x_train)
    print('Accuracy score for train set is =', accuracy_score(y_train, y_train_pred))
    print('Train Error =', round(Decimal(1 - accuracy_score(y_train, y_train_pred)), 7))
    cm_train = confusion_matrix(y_train, y_train_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm_train, annot=True, fmt='g')
    plt.title('Train Confusion Matrix')
    plt.show()
    y_train_proba = xgb.predict_proba(x_train)
    y_train_proba = y_train_proba[:, 1]
    fpr_train, tpr_train, threshold_train = roc_curve(y_train, y_train_proba)
