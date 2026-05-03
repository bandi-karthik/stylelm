def linearsvc(penalty_scale,large_small=False,scale=False,smote=False):
    #x_train, y_train, x_test,y_test= None 
    
    x_train, y_train,x_test,y_test = create_data()

    hamming_loss_train =[]
    hamming_loss_test = []
    exact_score_test = []
    exact_score_train = []

    for i in y_train.columns:
        print('checking', i)
        x_train, y_train,x_test,y_test = create_data()
        # data scaling
        if scale == True:
            sc = StandardScaler()
            x_train = sc.fit_transform(x_train)
            x_test = sc.transform(x_test)

        s_fold = skf(10,shuffle=True,random_state=42)
        model = GridSearchCV(cv=s_fold,estimator=LinearSVC(penalty='l1',multi_class='ovr',dual=False,max_iter=50000),param_grid={'C' : penalty_scale},n_jobs=-1)
        model.fit(x_train,y_train[i])

        print(f'For {i}....')
        print()
        print('best pair is', model.best_estimator_)
        print('CV Score is', model.best_score_)
        print()
        # print(x_train.shape)
        # print(y_train[i].shape)
        
        y_new = y_train[i]

        if large_small == False:

            # minority up sample
            if smote == True:
                balance = SMOTE(random_state=len(x_train))
                x_train, y_new = balance.fit_resample(x_train,y_new)

            # Building the best model using the best values obtained

            best_svc = model.best_estimator_.fit(x_train,y_new)

            # predictions 
            y_train_pred = best_svc.predict(x_train)
            y_test_pred = best_svc.predict(x_test)

            # hamming loss
            train_loss = hamming_loss(y_new,y_train_pred)
            test_loss = hamming_loss(y_test[i],y_test_pred)

            # Exact match
            train_exact = accuracy_score(y_new,y_train_pred)
            test_exact = accuracy_score(y_test[i],y_test_pred)

            print()
            print('Training hamming loss =', train_loss)
            print('Testing haming loss =', test_loss)
            print()
            print('Train Exact score =', train_exact)
            print('Test Exact score =', test_exact)
            print()
            print('Test Classification Report')
            print(classification_report(y_test[i],y_test_pred,zero_division=1))
            print()
            print('Train Confusion Matrix')
            cm = confusion_matrix(y_new,y_train_pred)
            sns.heatmap(cm,annot=True,fmt='g')
            plt.show()
            print('------------------------------------')

            hamming_loss_train.append(train_loss)
            hamming_loss_test.append(test_loss) 
            exact_score_train.append(train_exact)
            exact_score_test.append(test_exact)

    if smote==True :
        results['smote_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['smote_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['smote_svc_exact_train'] = [np.mean(exact_score_train)]
        results['smote_svc_exact_test'] = [np.mean(exact_score_test)]
    else :
        results['l1_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['l1_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['l1_svc_exact_train'] = [np.mean(exact_score_train)]
        results['l1_svc_exact_test'] = [np.mean(exact_score_test)]
