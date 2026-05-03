
            model = LSVC(penalty='l1',dual=False,max_iter = 6000)
            sk_fold = skf(5,shuffle=True,random_state=42)
            if best_c is None:
                linear_scv = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : penalty_scale},n_jobs=-1)
            else:
                linear_scv = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : best_c},n_jobs=-1)
            linear_scv.fit(x_train,y_train['diagnosis'])

            y_train_pred = linear_scv.predict(x_train)
            y_test_pred = linear_scv.predict(x_test)

            print(f'for run {i} the best model, C is = {linear_scv.best_estimator_} with train accuracy = {round(accuracy_score(y_train,y_train_pred),2)} test accuracy = {round(accuracy_score(y_test,y_test_pred),2)}')

        if find_best_c == False:

            while x_unlabel.shape[0] != 0:

                model = LSVC(penalty='l1',dual=False,max_iter = 6000)
                sk_fold = skf(5,shuffle=True,random_state=42)
                
                linear_scv = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : best_c},n_jobs=-1)
                linear_scv.fit(x_train,y_train['diagnosis'])
                
                unlabel_pred = linear_scv.decision_function(x_unlabel)
                unlabel_label = linear_scv.predict(x_unlabel)

                # getting highest value index
                best = np.argmax(np.abs(unlabel_pred)) 

                confident_row = x_unlabel.iloc[[best]] # best row
                confident_class = unlabel_label[best] # best row class
                
                # adding it to the train pool
                x_train = pd.concat([x_train,confident_row],ignore_index=True)
                y_train = pd.concat([y_train,pd.DataFrame([[confident_class]], columns=y_train.columns)], ignore_index=True)
