                
                # removing from the unlabeled set
                x_unlabel = x_unlabel.drop(index=best).reset_index(drop=True) # removing from unlabeled data

            if len(x_unlabel) == 0:
                #print(x_train.shape)

                # re training the model on full data

                model_re = LSVC(penalty='l1',dual=False,max_iter = 6000)
                sk_fold = skf(5,shuffle=True,random_state=42)
                
                linear_scv = GridSearchCV(estimator=model_re,cv=sk_fold,param_grid={'C' : best_c},n_jobs=-1)
                linear_scv.fit(x_train,y_train['diagnosis'])
                
                y_train_pred = linear_scv.predict(x_train)
                y_test_pred = linear_scv.predict(x_test)

                accuracy_train.append(accuracy_score(y_train,y_train_pred))
                accuracy_test.append(accuracy_score(y_test,y_test_pred))
                    
                f1_score_train.append(f1_score(y_train,y_train_pred))
                f1_score_test.append(f1_score(y_test,y_test_pred))

                precision_train.append(precision_score(y_train,y_train_pred))
                precision_test.append(precision_score(y_test,y_test_pred))

                recall_train.append(recall_score(y_train,y_train_pred))
                recall_test.append(recall_score(y_test,y_test_pred))

                y_train_proba = linear_scv.decision_function(x_train)
                y_test_proba = linear_scv.decision_function(x_test)


                auc_train.append(roc_auc_score(y_train,y_train_proba))
                auc_test.append(roc_auc_score(y_test,y_test_proba))

                


    if find_best_c == False:
        if stats==False:
            print()
            print('------------------------------------------')
            print()
            # plot for last iteration as the varibles hold the last data directly
            print('Showing confusion matrix, AUC for run =', 30)

            plot_fun(y_train,y_train_proba,y_test,y_test_proba,y_train_pred,y_test_pred,train=True,test=True)
            
            print()
            print()
            print('Average stats for the 30 iterations')
            df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_train' : [np.mean(f1_score_train)], 'f1_score_test' : [np.mean(f1_score_test)],
                            'AUC_train' : [np.mean(auc_train)], 'AUC_test':[np.mean(auc_test)], 'Precision_train' : [np.mean(precision_train)],'Precision_test':[np.mean(precision_test)], 
                            'Recall_train':[np.mean(recall_train)],'Recall_test':[np.mean(recall_test)]}
                
                
            df_stats = pd.DataFrame(df_stats)

            display(df_stats)
        else:
            df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_train' : [np.mean(f1_score_train)], 'f1_score_test' : [np.mean(f1_score_test)],
                            'AUC_train' : [np.mean(auc_train)], 'AUC_test':[np.mean(auc_test)], 'Precision_train' : [np.mean(precision_train)],'Precision_test':[np.mean(precision_test)], 
                            'Recall_train':[np.mean(recall_train)],'Recall_test':[np.mean(recall_test)]}
                
                
            df_stats = pd.DataFrame(df_stats)

            display(df_stats)

# finding the best c
semi_svc(find_best_c=True)

semi_svc(best_c=[0.1])
