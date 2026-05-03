def evaluate_roc_metrics_section_001(train_curve, test_curve):
    train_fpr, train_tpr, train_auc = train_curve
    test_fpr, test_tpr, test_auc = test_curve

    print()
    print('ROC_AUC train Score = ', train_auc)
    print()
    plt.figure(figsize=(6, 5))
    plt.plot(train_fpr, train_tpr)
    plt.plot([0, 1], [0, 1], label='optimal classifier')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1, 1], [1, 1], label='TH = 0', c='r')
    plt.scatter([0, 0], [0, 0], label='TH = 1', c='g')
    plt.title('Train ROC')
    plt.legend()
    plt.show()

    print()
    print('ROC_AUC test Score = ', test_auc)
    print()
    plt.figure(figsize=(6, 5))
    plt.plot(test_fpr, test_tpr)
    plt.plot([0, 1], [0, 1], label='optimal classifier')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1, 1], [1, 1], label='TH = 0', c='r')
    plt.scatter([0, 0], [0, 0], label='TH = 1', c='g')
    plt.title('test ROC')
    plt.legend()
    plt.show()


xgb_class(x_train_normal, y_train_normal, x_test_normal, y_test_normal)
