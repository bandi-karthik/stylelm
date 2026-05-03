def evaluate_multinomial_naive_bayes():
    def Multi_bayes(i):
        for l in range(i, i + 1):
            df_time_features_range = split_data(l)
            df_time_features_train = copy.deepcopy(df_time_features_range)
            df_time_features_test = copy.deepcopy(df_time_features_range)
            df_time_features_train = df_time_features_train[df_time_features_train['test_train'] == 'train']
            df_time_features_train.reset_index(drop=True, inplace=True)
            df_time_features_test = df_time_features_test[df_time_features_test['test_train'] == 'test']
            df_time_features_test.reset_index(drop=True, inplace=True)
            label_codes = {'bending1': 1, 'bending2': 1, 'cycling': 2, 'lying': 3, 'sitting': 4, 'standing': 5, 'walking': 6}
            df_time_features_train['label_class'] = df_time_features_train.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class, axis=1)
            df_time_features_test['label_class'] = df_time_features_test.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class, axis=1)
            features_range = []
            for i in df_time_features_range.iloc[:, 0:len(df_time_features_range.columns) - 2]:
                features_range.append(i)
            features_range = features_range + ['label_class']
            x = df_time_features_train[features_range[:len(features_range) - 1]]
            y = df_time_features_train['label_class']
            x_test = df_time_features_test[features_range[:len(features_range) - 1]]
            y_test = df_time_features_test['label_class']
            cv_kf = SKFold(5, shuffle=True, random_state=42)
            model_mnb = MNB()
            cv_score = cross_val_score(estimator=model_mnb, X=x, y=y, cv=cv_kf, scoring='accuracy')
            cv_score = cv_score.mean()
            print('l = ' + str(l) + ', ' + 'Score is ' + str(round(cv_score, 4)) + ', Test Error is ' + str(round(1 - cv_score, 4)))
            return (model_mnb, x, y, x_test, y_test)
    for i in range(1, 21):
        Multi_bayes(i)
    model_full_1, x_train_full, y_train_full, x_test_full, y_test_full = Multi_bayes(14)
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
    plt.title('Multinomial NB Train ROC')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.legend(loc='lower right')
    plt.show()


evaluate_multinomial_naive_bayes()
