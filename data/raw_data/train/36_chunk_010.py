                
                df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'f1_score_train' : [np.mean(f1_score_train)],
                                'AUC_train' : [np.mean(auc_train)], 'Precision_train' : [np.mean(precision_train)], 'Recall_train':[np.mean(recall_train)]}
            else:
                df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'f1_score_train' : [np.mean(f1_score_train)],
                                'AUC_train' : [np.mean(auc_train)], 'Precision_train' : [np.mean(precision_train)], 'Recall_train':[np.mean(recall_train)]}
            
        if type =='test':
            if stats==False:
                print()
                print('------------------------------------------')
                print()
                print('Showing confusion matrix, AUC for run =', 30)
                # plot for last iteration as the varibles hold the last data directly
                if run=='spectral':
                    plot_fun(y_train,y_train_proba,y_test,y_train_proba,y_pred,y_pred,test=True)
                else:
                    plot_fun(y_train,y_pred,y_test,y_pred,y_pred,y_pred,test=True)

                df_stats = {'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_test' : [np.mean(f1_score_test)], 'AUC_test':[np.mean(auc_test)],
                            'Precision_test':[np.mean(precision_test)], 'Recall_test':[np.mean(recall_test)]}
            else:
                df_stats = {'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_test' : [np.mean(f1_score_test)], 'AUC_test':[np.mean(auc_test)],
                            'Precision_test':[np.mean(precision_test)], 'Recall_test':[np.mean(recall_test)]}
                
        
        df_stats = pd.DataFrame(df_stats)    
        display(df_stats)

    else:
        for i in range(1,31):
            print()
            print()
            print('For itteration', i)
            print()
            print()
            df_train, df_test = get_data(i, full_data=True)
            data = df_train
            x = data.iloc[:, :30]

            scale = SS()
            x = scale.fit_transform(x)
            for gam in [0.01, 0.05, 0.1, 0.5, 1]:
                model = SpectralClustering(n_clusters=2, affinity='rbf',random_state=i,gamma=gam)

                labels = model.fit_predict(x)

                y_true = data['diagnosis'].values
                y_true = y_true.astype(int)

                true_label_1_count = np.sum(y_true==1)
                true_label_0_count = np.sum(y_true==0)

                

                model_label_1 = list(labels).count(1)
                model_label_0 = list(labels).count(0)
                print('------------------------------------')

                print(f'For gamma {gam} the class 1 diff is {abs(true_label_1_count-model_label_1)} and class 0 diff is {abs(true_label_0_count-model_label_0)}')

                print('actual 1st class count = ',true_label_1_count)
                print('actual 2nd class count =', true_label_0_count)
                print()
                print('cluster class 1 count =', model_label_1)
                print('cluster class 0 count =', model_label_0)
