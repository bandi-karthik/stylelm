    
    print()
    print()
    roc_train_score = roc_auc_score(y_train,y_train_proba)
    print('ROC_AUC train Score = ',roc_train_score)
    print()
    plt.figure(figsize=(6,5))
    plt.plot(fpr_train,tpr_train)
    plt.plot([0,1],[0,1],label='optimal classifier')
    plt.xlabel('Flase Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1,1],[1,1],label='TH = 0',c='r')
    plt.scatter([0,0],[0,0], label='TH = 1',c='g')
    plt.title('Train ROC')
    plt.legend()
    plt.show()

    print()
    print('---------- Testing Results -------------')
    print()

    # Test Results
    y_test_pred = xgb.predict(x_test) # test predict

    # Test Accuracy Score 
    print('Accuracy score for Test set is =', accuracy_score(y_test,y_test_pred))
    print('Test Error =', round(Decimal(1- accuracy_score(y_test,y_test_pred)),7))

    # Test Confusion matrix
    cm_test = confusion_matrix(y_test,y_test_pred)
    plt.figure(figsize=(6,5))
    sns.heatmap(cm_test,annot=True,fmt='g')
    plt.title('Test Confusion Matrix')
    plt.show()
    

    # ROC Auc Test
    y_test_proba = xgb.predict_proba(x_test)
    y_test_proba = y_test_proba[:,1]
    
    fpr_test, tpr_test, threshold_test = roc_curve(y_test,y_test_proba)
    
    print()
    print()
    roc_test_score = roc_auc_score(y_test,y_test_proba)
    print('ROC_AUC test Score = ',roc_test_score)
    print()
    plt.figure(figsize=(6,5))
    plt.plot(fpr_test,tpr_test)
    plt.plot([0,1],[0,1],label='optimal classifier')
    plt.xlabel('Flase Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1,1],[1,1],label='TH = 0',c='r')
    plt.scatter([0,0],[0,0], label='TH = 1',c='g')
    plt.title('test ROC')
    plt.legend()
    plt.show()
    
    
xgb_class(x_train_normal,y_train_normal,x_test_normal,y_test_normal)
