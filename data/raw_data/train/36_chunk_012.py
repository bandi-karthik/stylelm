def passive_active_learn(c_param,best_c=False,stat_average=False,type=None):

    df_passive_train = copy.deepcopy(df_train)
    df_passive_test = copy.deepcopy(df_test)


    if best_c == True:
        x_train = df_passive_train.iloc[:,:4]
        y_train = df_passive_train.iloc[:,4:]

        model = LSVC(penalty='l1',dual=False,max_iter = 7000,random_state=42)
        sk_fold = skf(5,shuffle=True,random_state=42)
                
        scv_model = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : c_param},n_jobs=-1)
        scv_model.fit(x_train,y_train['class'])

        print('The Best C for svc is = ', scv_model.best_estimator_)

        return scv_model.best_estimator_.C

    else: 
        
        def inner_fun():
            passive_stats = {'samples' :[(i+1)*10 for i in range(90)] , 'average_train_error' : [0]*90, 'average_test_error' : [0]*90 }

            
            for i in range(1,51):
                
                records_index = []

                total_index = list(df_passive_train.index)

                train_error = []
                test_error = []

                while len(records_index) != 900:

                    if (type=='passive') or (type=='active' and len(records_index)==0):
    
                        
                        selected_index = np.random.choice(len(total_index),10,replace=False) # taing 10 records 

                        total_index = list(set(total_index) - set(selected_index)) # remove from total_index

                        for j in selected_index:
                            records_index.append(j) # current selected

                        x_train = df_passive_train.iloc[records_index][['feature_1','feature_2','feature_3','feature_4']]
                        y_train = df_passive_train.iloc[records_index][['class']]

                        x_test = df_passive_test[['feature_1','feature_2','feature_3','feature_4']]
                        y_test = df_passive_test[['class']]

                        model_linear = LSVC(penalty='l1',dual=False,max_iter = 7000,random_state=i,C=c_param)

                        try: # maing sure that the random choosen data has both classes, if not I will call the random again
                            model_linear.fit(x_train,y_train['class'])
                        except:
                                inner_fun()

                        y_train_pred = model_linear.predict(x_train)
                        y_test_pred = model_linear.predict(x_test)

                        train_error.append(1-accuracy_score(y_train,y_train_pred))
                        test_error.append(1-accuracy_score(y_test,y_test_pred))

                    else:
                        hyper_coeff = list(model_linear.coef_.flatten())
                        hyper_inter = model_linear.intercept_[0]

                        distance_index = {}

                        for s in total_index:
                            current_data_row = df_passive_train.iloc[s][['feature_1','feature_2','feature_3','feature_4']]
                            distance_index[s] = np.abs(np.dot(current_data_row ,hyper_coeff) + hyper_inter) / np.linalg.norm(hyper_coeff) 

                        selected_10 = sorted(distance_index.items(), key=lambda x: x[1])[:10]
                        selected_10 = [k for k,v in selected_10]

                        for k in selected_10:
                            records_index.append(k)

                        total_index = list(set(total_index) - set(selected_10))

                        x_train = df_passive_train.iloc[records_index][['feature_1','feature_2','feature_3','feature_4']]
                        y_train = df_passive_train.iloc[records_index][['class']]

                        x_test = df_passive_test[['feature_1','feature_2','feature_3','feature_4']]
                        y_test = df_passive_test[['class']]

                        model_linear = LSVC(penalty='l1',dual=False,max_iter = 7000,random_state=i,C=c_param)
                        model_linear.fit(x_train,y_train['class'])

                        y_train_pred = model_linear.predict(x_train)
                        y_test_pred = model_linear.predict(x_test)

                        train_error.append(1-accuracy_score(y_train,y_train_pred))
                        test_error.append(1-accuracy_score(y_test,y_test_pred))


                if stat_average == False:
                    print('**** for itteration =', i)
                    print('Train errors are')
                    print(train_error)
                    print()
                    print('Test errors are')
                    print(test_error)
                    print('-------------------------------')
                
                for j in range(0,90):
   
                    passive_stats['average_train_error'][j] = (passive_stats['average_train_error'][j]+ train_error[j]) / 50
                    passive_stats['average_test_error'][j] = (passive_stats['average_test_error'][j]+ test_error[j]) / 50

            if stat_average == True:
                passive_stats = pd.DataFrame(passive_stats)
                return passive_stats

        return inner_fun()
