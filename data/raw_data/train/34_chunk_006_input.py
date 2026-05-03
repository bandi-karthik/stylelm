def compute_bootstrap_confidence_intervals():
    print('Total Number of Trees generated = ', len(RFC.estimators_))
    print('First Tree')
    plt.figure(figsize=(15, 8))
    plot_tree(RFC.estimators_[0])
    plt.show()
    RFC_balance = RandomForestClassifier(bootstrap=True, class_weight='balanced', oob_score=True)
    x_train_balance = df_train.iloc[:, 1:]
    y_train_balance = df_train.iloc[:, 0]
    x_test_balance = df_test.iloc[:, 1:]
    y_test_balance = df_test.iloc[:, 0]
    RFC_balance.fit(x_train_balance, y_train_balance)
    y_train_pred_balance = RFC_balance.predict(x_train_balance)
    y_test_pred_balance = RFC_balance.predict(x_test_balance)
    print('OOB_Score is (balanced model) =', RFC_balance.oob_score_)
    print('Accuracy score for train set is (balanced model) =', accuracy_score(y_train_balance, y_train_pred_balance))
    cm_train_balance = confusion_matrix(y_train_balance, y_train_pred_balance)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm_train_balance, annot=True, fmt='g')
    plt.title('Train Confusion Matrix (balanced model)')
    plt.show()
    y_train_proba_balance = RFC_balance.predict_proba(x_train_balance)
    y_train_proba_balance = y_train_proba_balance[:, 1]
    fpr_train_balance, tpr_train_balance, threshold_train_balance = roc_curve(y_train_balance, y_train_proba_balance)
    print()
    print()
    roc_train_score_balance = roc_auc_score(y_train_balance, y_train_proba_balance)
    print('ROC_AUC train Score = ', roc_train_score_balance)
    print()
    plt.figure(figsize=(6, 5))
    plt.plot(fpr_train_balance, tpr_train_balance)
    plt.plot([0, 1], [0, 1], label='optimal classifier')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1, 1], [1, 1], label='TH = 0', c='r')
    plt.scatter([0, 0], [0, 0], label='TH = 1', c='g')
    plt.title('Train ROC (balanced)')
    plt.legend()
    plt.show()


compute_bootstrap_confidence_intervals()
