def semi_svc(best_c=None,find_best_c=False,stats=False):
    
    f1_score_train = []
    auc_train = []
    accuracy_train = []
    precision_train = []
    recall_train = []

    f1_score_test = []
    auc_test = []
    accuracy_test = []
    precision_test = []
    recall_test = []


    for i in range(1,31):
        penalty_scale = np.logspace(-1,8,20)
            
        x_label, x_unlabel,x_test,y_test = get_label_data(i)

        # label partition 
        x_train = x_label.iloc[:,:30]
        y_train = x_label.iloc[:,30:]

        scale = SS()
        x_train = scale.fit_transform(x_train)
        x_test = scale.transform(x_test)
        x_unlabel = scale.transform(x_unlabel)

        x_train = pd.DataFrame(x_train)
        x_test = pd.DataFrame(x_test)
        x_unlabel = pd.DataFrame(x_unlabel)

        if find_best_c == True:
