def evaluate_l1_multiclass_logistic_regression():
    model_full_1, x_train_full, y_train_full, x_test_full, y_test_full = l1_multi(5)
    model_full = model_full_1.fit(x_train_full, y_train_full)
    y_full_pred = model_full.predict(x_train_full)
    confusion_full = cm(y_train_full, y_full_pred)
    print('confusion Matrix is')
    print(confusion_full)
    print()
    print()
    y_full_prob = model_full.predict_proba(x_train_full)
    labels = {1: 'bending', 2: 'cycling', 3: 'lying', 4: 'sitting', 5: 'standing', 6: 'walking'}
    fpr_values = {}
    tpr_values = {}
    auc_scores = {}
    for i in range(1, 7):
        fpr, tpr, th = roc_curve(y_full_pred == i, y_full_prob[:, i - 1])
        fpr_values[labels[i]] = fpr
        tpr_values[labels[i]] = tpr
        auc_scores[labels[i]] = roc_auc_score(y_full_pred == i, y_full_prob[:, i - 1])
    plt.figure(figsize=(10, 6))
    for i in labels.values():
        plt.plot(fpr_values[i], tpr_values[i], label=str(i) + ' AUC ' + str(round(auc_scores[i], 4)))
    plt.plot([0, 1], [0, 1], linestyle='dotted')
    plt.scatter([1, 1], [1, 1], label='TH = 0', c='r')
    plt.scatter([0, 0], [0, 0], label='TH = 1', c='g')
    plt.title('L1 Pen Multinomial Train ROC')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.legend(loc='lower right')
    plt.show()
    model_full_1, x_train_full, y_train_full, x_test_full, y_test_full = l1_multi(5)
    model_full = model_full_1.fit(x_train_full, y_train_full)
    y_full_pred = model_full.predict(x_test_full)
    confusion_full = cm(y_test_full, y_full_pred)
    print('confusion Matrix is')
    print(confusion_full)
    print()
    print()
    y_full_prob = model_full.predict_proba(x_test_full)
    labels = {1: 'bending', 2: 'cycling', 3: 'lying', 4: 'sitting', 5: 'standing', 6: 'walking'}
    fpr_values = {}
    tpr_values = {}
    auc_scores = {}
    for i in range(1, 7):
        fpr, tpr, th = roc_curve(y_full_pred == i, y_full_prob[:, i - 1])
        fpr_values[labels[i]] = fpr
        tpr_values[labels[i]] = tpr
        auc_scores[labels[i]] = roc_auc_score(y_full_pred == i, y_full_prob[:, i - 1])
    plt.figure(figsize=(10, 6))
    for i in labels.values():
        plt.plot(fpr_values[i], tpr_values[i], label=str(i) + ' AUC ' + str(round(auc_scores[i], 4)))
    plt.plot([0, 1], [0, 1], linestyle='dotted')
    plt.scatter([1, 1], [1, 1], label='TH = 0', c='r')
    plt.scatter([0, 0], [0, 0], label='TH = 1', c='g')
    plt.title('L1 Pen Multinomial Test ROC')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.legend(loc='lower right')
    plt.show()


evaluate_l1_multiclass_logistic_regression()
