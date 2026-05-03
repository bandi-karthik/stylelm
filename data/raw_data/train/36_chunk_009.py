
                cluster_0_index = [i[0] for i in distances_0_cluster]
                cluster_1_index = [i[0] for i in distances_1_cluster]

                # print(cluster_0_index)
                # print()
                # print(cluster_1_index)


                # majority
                cluster_0_mode = data.iloc[cluster_0_index]['diagnosis'].mode().iloc[0]
                cluster_1_mode = data.iloc[cluster_1_index]['diagnosis'].mode().iloc[0]

                y_true = data['diagnosis'].values
                y_pred = np.empty_like(y_true)
                y_pred[label_0_index] = [cluster_0_mode] * len(label_0_index)
                y_pred[label_1_index] = [cluster_1_mode] * len(label_1_index)

                y_true = y_true.astype(int)
                y_pred = y_pred.astype(int) 

            if type=='train':
                accuracy_train.append(accuracy_score(y_true, y_pred))
                precision_train.append(precision_score(y_true, y_pred))
                recall_train.append(recall_score(y_true, y_pred))
                f1_score_train.append(f1_score(y_true, y_pred, ))
                auc_train.append(roc_auc_score(y_true, y_pred))
                

            if type =='test':

                accuracy_test.append(accuracy_score(y_true, y_pred))
                precision_test.append(precision_score(y_true, y_pred))
                recall_test.append(recall_score(y_true, y_pred))
                f1_score_test.append(f1_score(y_true, y_pred, ))
                auc_test.append(roc_auc_score(y_true, y_pred))


                                
        if type=='train':
            if stats==False:
                print()
                print('------------------------------------------')
                print()
                print('Showing confusion matrix, AUC for run =', 30)
                # plot for last iteration as the varibles hold the last data directly
                if run=='spectral':
                    plot_fun(y_train,y_train_proba,y_test,y_train_proba,y_pred,y_pred,train=True)
                else:
                    plot_fun(y_train,y_pred,y_test,y_pred,y_pred,y_pred,train=True)
