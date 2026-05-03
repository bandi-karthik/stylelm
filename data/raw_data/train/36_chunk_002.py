def plot_fun(y_train,y_train_proba,y_test,y_test_proba,y_train_pred,y_test_pred,train=False,test=False):

        def train_plot():

                fpr_train, tpr_train, threshold_train = roc_curve(y_train,y_train_proba)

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

                cm_train = confusion_matrix(y_train,y_train_pred)
                plt.figure(figsize=(6,5))
                sns.heatmap(cm_train,annot=True,fmt='g')
                plt.title('Train Confusion Matrix')
                plt.show()

        def test_plot():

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

                cm_test = confusion_matrix(y_test,y_test_pred)
                plt.figure(figsize=(6,5))
                sns.heatmap(cm_test,annot=True,fmt='g')
                plt.title('Test Confusion Matrix')
                plt.show()
        
        if train == True:
                train_plot()
        if test == True:
                test_plot()

x_train,y_train,x_test,y_test = get_data(42)
