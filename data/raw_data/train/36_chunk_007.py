def k_means_spectral_model(type=None,run=None,find_gamma=False,best_gamma=None,stats=False):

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
    

    if find_gamma == False:
         
        for i in range(1,31):
            df_train, df_test = get_data(i, full_data=True)

            # using same name convention for both train and test
            if type == 'train':
                data = df_train
            else:
                data = df_test
            x = data.iloc[:, :30]
        

            if run == 'spectral':
                scale = SS()
                x= scale.fit_transform(x)

                model = SpectralClustering(n_clusters=2, affinity='rbf',random_state=i,gamma=best_gamma)

                labels = model.fit_predict(x)
                y_true = data['diagnosis'].values
                y_true = y_true.astype(int)

                # getting probability as average for roc plots
                proba_0 = y_true[labels==0].mean()
                proba_1 = y_true[labels==1].mean()
                y_pred = labels
                y_train_proba = [] # converting 0 and 1 to proba score
                for a in labels:
                    if a==0:
                        y_train_proba.append(proba_0)
                    else:
                        y_train_proba.append(proba_1)
                y_train_proba = np.array(y_pred)
