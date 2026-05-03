# family, Genus and Species are the labels

df_train

# building SVM

results = {}

def svc_model(penalty_scale,kernel_scale,large_small = False, scale = False):
    # seperating the independent and dependent variables
    y_train = df_train[df_train.columns[df_train.columns.isin(['Family','Genus','Species'])]]
    x_train = df_train[df_train.columns[~df_train.columns.isin(['Family','Genus','Species'])]]

    y_test = df_test[df_test.columns[df_test.columns.isin(['Family','Genus','Species'])]]
    x_test = df_test[df_test.columns[~df_test.columns.isin(['Family','Genus','Species'])]]

    x_train = x_train.drop('RecordID',axis=1)
    x_test = x_test.drop('RecordID',axis=1)

    hamming_loss_train = []
    hamming_loss_test = []
    exact_score_train = []
    exact_score_test = []

    if scale == True:
        sc = StandardScaler()
        x_train = sc.fit_transform(x_train)
        x_test = sc.transform(x_test)


    for i in y_train.columns:
        s_fold = skf(10,shuffle=True,random_state=42)
        model = GridSearchCV(cv=s_fold,estimator=SVC(kernel='rbf',decision_function_shape='ovr'),param_grid={'C' : penalty_scale, 'gamma':kernel_scale},n_jobs=-1)
        model.fit(x_train,y_train[i])

        print(f'For {i}....')
        print()
        print('best pair is', model.best_estimator_)
        print('CV Score is', model.best_score_)
        print()
        

        if large_small == False:
            # Beuilding the best model using the best values obtained

            best_svc = model.best_estimator_.fit(x_train,y_train[i])

            # predictions 
            y_train_pred = best_svc.predict(x_train)
            y_test_pred = best_svc.predict(x_test)

            # hamming loss
            train_loss = hamming_loss(y_train[i],y_train_pred)
            test_loss = hamming_loss(y_test[i],y_test_pred)

            # Exact match
            train_exact = accuracy_score(y_train[i],y_train_pred)
            test_exact = accuracy_score(y_test[i],y_test_pred)

            print()
            print('Training hamming loss =', train_loss)
            print('Testing haming loss =', test_loss)
            print()
            print('Train Exact score =', train_exact)
            print('Test Exact score =', test_exact)
            print()
            print('Test Classification Report')
            print(classification_report(y_test[i],y_test_pred))
            print('------------------------------------')

            hamming_loss_train.append(train_loss)
            hamming_loss_test.append(test_loss) 
            exact_score_train.append(train_exact)
            exact_score_test.append(test_exact)
    
    #return np.mean(hamming_loss_train), np.mean(hamming_loss_test), np.mean(exact_score_train), np.mean(exact_score_test)

    if scale==True and large_small==False:
        results['scaled_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['scaled_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['scaled_svc_exact_train'] = [np.mean(exact_score_train)]
        results['scaled_svc_exact_test'] = [np.mean(exact_score_test)]
    elif scale==False and large_small==False:
        results['svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['svc_exact_train'] = [np.mean(exact_score_train)]
        results['svc_exact_test'] = [np.mean(exact_score_test)]
