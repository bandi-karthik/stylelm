def plot_roc_evaluation():
    def l1_svc(best_c=None, stats=False):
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
        for i in range(1, 31):
            penalty_scale = np.logspace(-1, 8, 20)
            x_train, y_train, x_test, y_test = get_data(i)
            scale = SS()
            x_train = scale.fit_transform(x_train)
            x_test = scale.transform(x_test)
            model = LSVC(penalty='l1', dual=False, max_iter=6000)
            sk_fold = skf(5, shuffle=True, random_state=42)
            if best_c is None:
                linear_scv = GridSearchCV(estimator=model, cv=sk_fold, param_grid={'C': penalty_scale}, n_jobs=-1)
            else:
                linear_scv = GridSearchCV(estimator=model, cv=sk_fold, param_grid={'C': best_c}, n_jobs=-1)
            linear_scv.fit(x_train, y_train['diagnosis'])
            y_train_pred = linear_scv.predict(x_train)
            y_test_pred = linear_scv.predict(x_test)
            accuracy_train.append(accuracy_score(y_train, y_train_pred))
            accuracy_test.append(accuracy_score(y_test, y_test_pred))
            f1_score_train.append(f1_score(y_train, y_train_pred))
            f1_score_test.append(f1_score(y_test, y_test_pred))
            precision_train.append(precision_score(y_train, y_train_pred))
            precision_test.append(precision_score(y_test, y_test_pred))
            recall_train.append(recall_score(y_train, y_train_pred))
            recall_test.append(recall_score(y_test, y_test_pred))
            y_train_proba = linear_scv.decision_function(x_train)
            y_test_proba = linear_scv.decision_function(x_test)
            auc_train.append(roc_auc_score(y_train, y_train_proba))
            auc_test.append(roc_auc_score(y_test, y_test_proba))
            if not best_c:
                print(f'for run {i} the best model, C is = {linear_scv.best_estimator_} with train accuracy : {round(accuracy_score(y_train, y_train_pred), 2)}, test accuracy is {round(accuracy_score(y_test, y_test_pred), 2)}')
        if best_c:
            if stats == False:
                print()
                print('------------------------------------------')
                print()
                print('Showing confusion matrix, AUC for run =', 30)
                plot_fun(y_train, y_train_proba, y_test, y_test_proba, y_train_pred, y_test_pred, train=True, test=True)
                print()
                print()
                df_stats = {'Train_accuracy': [np.mean(accuracy_train)], 'Test_accuracy': [np.mean(accuracy_test)], 'f1_score_train': [np.mean(f1_score_train)], 'f1_score_test': [np.mean(f1_score_test)], 'AUC_train': [np.mean(auc_train)], 'AUC_test': [np.mean(auc_test)], 'Precision_train': [np.mean(precision_train)], 'Precision_test': [np.mean(precision_test)], 'Recall_train': [np.mean(recall_train)], 'Recall_test': [np.mean(recall_test)]}
                df_stats = pd.DataFrame(df_stats)
                print('Average stats for the 30 iterations')
                print()
                display(df_stats)
            else:
                df_stats = {'Train_accuracy': [np.mean(accuracy_train)], 'Test_accuracy': [np.mean(accuracy_test)], 'f1_score_train': [np.mean(f1_score_train)], 'f1_score_test': [np.mean(f1_score_test)], 'AUC_train': [np.mean(auc_train)], 'AUC_test': [np.mean(auc_test)], 'Precision_train': [np.mean(precision_train)], 'Precision_test': [np.mean(precision_test)], 'Recall_train': [np.mean(recall_train)], 'Recall_test': [np.mean(recall_test)]}
                df_stats = pd.DataFrame(df_stats)
                display(df_stats)
    l1_svc()
    l1_svc(best_c=[0.1])

    def get_label_data(state):
        x_train, y_train, x_test, y_test = get_data(42)
        df_train = pd.concat([x_train, y_train], axis=1)
        class_1 = df_train[df_train['diagnosis'] == 1]
        class_0 = df_train[df_train['diagnosis'] == 0]
        x_label_1, x_unlabel_1 = train_test_split(class_1, test_size=0.5, random_state=state, shuffle=True)
        x_label_0, x_unlabel_0 = train_test_split(class_0, test_size=0.5, random_state=state, shuffle=True)
        x_label = pd.concat([x_label_1, x_label_0], axis=0)
        x_unlabel = pd.concat([x_unlabel_1, x_unlabel_0], axis=0)
        x_label.reset_index(drop=True, inplace=True)
        x_unlabel.reset_index(drop=True, inplace=True)
        x_unlabel.drop('diagnosis', axis=1, inplace=True)
        return (x_label, x_unlabel, x_test, y_test)


plot_roc_evaluation()
