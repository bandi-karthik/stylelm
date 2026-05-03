
                if roc_auc_score(y_true,y_train_proba) < roc_auc_score(y_true,1-y_train_proba):
                    y_train_proba = 1-y_train_proba
                else:
                    y_train_proba = y_train_proba

                #plot_fun(y_train,y_train_proba,y_test,y_train_proba,y_pred,y_pred,train=True)
            
            if run == 'kmeans':

                model = KMeans(init='random', n_init=15, n_clusters=2, random_state=i).fit(x)

                labels = model.labels_
                centers = model.cluster_centers_


                label_0_index = []
                label_1_index = []

                for j,k in enumerate(labels):
                    if k==0:
                        label_0_index.append(j)
                    else:
                        label_1_index.append(j)


                distances_0_cluster = {}
                distances_1_cluster = {}

                for l in label_0_index:
                    row = x.loc[l].values 

                    dist = np.sum((row - centers[0])**2)**0.5

                    distances_0_cluster[l] = [float(round(dist,2))]

                for m in label_1_index:
                    row = x.loc[m].values

                    # distance using euclidean
                    dist = np.sum((row - centers[1])**2)**0.5

                    distances_1_cluster[m] = [float(round(dist,2))]
                
                distances_0_cluster = sorted(distances_0_cluster.items(), key=lambda x: x[1])[:30]
                distances_1_cluster = sorted(distances_1_cluster.items(), key=lambda x: x[1])[:30]
