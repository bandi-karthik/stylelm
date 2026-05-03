import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC as LSVC
from sklearn.model_selection import StratifiedKFold as skf
from sklearn.model_selection import GridSearchCV
from sklearn.preprocessing import StandardScaler as SS
from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score, precision_score, recall_score, roc_curve
from sklearn.metrics import roc_auc_score, confusion_matrix
import statistics
import matplotlib.pyplot as plt 
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.cluster import SpectralClustering
from sklearn.svm import SVC
import copy

# it is given wdbc.names that it has 30 features along with id and class.
columns = ['id','diagnosis']
for i in range(1,31):
    columns.append(str('feature_')+str(i))
df = pd.read_csv('../data/wdbc.data',names=columns)

df['diagnosis'].unique()

# splitting the data

def get_data(state,full_data=False):
    class_m = df[df['diagnosis']=='M']
    y_train_m = df[df['diagnosis']=='M']['diagnosis']
    class_m = class_m.iloc[:,2:]

    class_b = df[df['diagnosis']=='B']
    class_b = class_b.iloc[:,2:]

    df_train_m , df_test_m = train_test_split(class_m,test_size=0.2,random_state=state,shuffle=True)
    df_train_b , df_test_b = train_test_split(class_b,test_size=0.2,random_state=state,shuffle=True)

    # ading the class
    df_train_b['diagnosis'] = 'B'
    df_test_b['diagnosis'] = 'B'
    df_train_m['diagnosis'] = 'M'
    df_test_m['diagnosis'] = 'M'

    df_train = pd.concat([df_train_m,df_train_b],axis=0)
    df_test = pd.concat([df_test_m,df_test_b],axis=0)

    df_train.reset_index(drop=True,inplace=True)
    df_test.reset_index(drop=True,inplace=True)

    label = {'M':1,'B':0}

    df_train['diagnosis'] = df_train['diagnosis'].apply(lambda x: label[x] if x else x)
    df_test['diagnosis'] = df_test['diagnosis'].apply(lambda x: label[x] if x else x)

    x_train = df_train.iloc[:,:30]
    y_train = df_train.iloc[:,30:]

    x_test = df_test.iloc[:,:30]
    y_test = df_test.iloc[:,30:]

    if full_data ==True:
        return df_train, df_test 
    else:
        return x_train,y_train,x_test,y_test

def plot_fun(y_train,y_train_proba,y_test,y_test_proba,y_train_pred,y_test_pred,train=False,test=False):

        def train_plot():

                fpr_train, tpr_train, threshold_train = roc_curve(y_train,y_train_proba)

                print()
                print()
                roc_train_score = roc_auc_score(y_train,y_train_proba)
                print('ROC_AUC train Score = ',roc_train_score)
                print()
                plt.figure(figsize=(6,5))
                plt.plot(fpr_train,tpr_train)
                plt.plot([0,1],[0,1],label='optimal classifier')
                plt.xlabel('Flase Positive Rate')
                plt.ylabel('True Positive Rate')
                plt.scatter([1,1],[1,1],label='TH = 0',c='r')
                plt.scatter([0,0],[0,0], label='TH = 1',c='g')
                plt.title('Train ROC')
                plt.legend()
                plt.show()

                cm_train = confusion_matrix(y_train,y_train_pred)
                plt.figure(figsize=(6,5))
                sns.heatmap(cm_train,annot=True,fmt='g')
                plt.title('Train Confusion Matrix')
                plt.show()

        def test_plot():

                fpr_test, tpr_test, threshold_test = roc_curve(y_test,y_test_proba)

                print()
                print()
                roc_test_score = roc_auc_score(y_test,y_test_proba)
                print('ROC_AUC test Score = ',roc_test_score)
                print()
                plt.figure(figsize=(6,5))
                plt.plot(fpr_test,tpr_test)
                plt.plot([0,1],[0,1],label='optimal classifier')
                plt.xlabel('Flase Positive Rate')
                plt.ylabel('True Positive Rate')
                plt.scatter([1,1],[1,1],label='TH = 0',c='r')
                plt.scatter([0,0],[0,0], label='TH = 1',c='g')
                plt.title('test ROC')
                plt.legend()
                plt.show()

                cm_test = confusion_matrix(y_test,y_test_pred)
                plt.figure(figsize=(6,5))
                sns.heatmap(cm_test,annot=True,fmt='g')
                plt.title('Test Confusion Matrix')
                plt.show()
        
        if train == True:
                train_plot()
        if test == True:
                test_plot()

x_train,y_train,x_test,y_test = get_data(42)

def l1_svc(best_c=None,stats=False):
    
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


    for i in range(1,31):
        penalty_scale = np.logspace(-1,8,20)
            
        x_train,y_train,x_test,y_test = get_data(i)

        scale = SS()
        x_train = scale.fit_transform(x_train)
        x_test = scale.transform(x_test)

        model = LSVC(penalty='l1',dual=False,max_iter = 6000)
        sk_fold = skf(5,shuffle=True,random_state=42)
        if best_c is None:
            linear_scv = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : penalty_scale},n_jobs=-1)
        else:
            linear_scv = GridSearchCV(estimator=model,cv=sk_fold,param_grid={'C' : best_c},n_jobs=-1)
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

        if not best_c :
            print(f'for run {i} the best model, C is = {linear_scv.best_estimator_} with train accuracy : {round(accuracy_score(y_train,y_train_pred),2)}, test accuracy is {round(accuracy_score(y_test,y_test_pred),2)}')

                
    if best_c:
        if stats==False:
            print()
            print('------------------------------------------')
            print()
            # plot for last iteration as the varibles hold the last data directly
            print('Showing confusion matrix, AUC for run =', 30)
            plot_fun(y_train,y_train_proba,y_test,y_test_proba,y_train_pred,y_test_pred,train=True,test=True)
            print()
            print()
        
            df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_train' : [np.mean(f1_score_train)], 'f1_score_test' : [np.mean(f1_score_test)],
                    'AUC_train' : [np.mean(auc_train)], 'AUC_test':[np.mean(auc_test)], 'Precision_train' : [np.mean(precision_train)],'Precision_test':[np.mean(precision_test)], 
                    'Recall_train':[np.mean(recall_train)],'Recall_test':[np.mean(recall_test)]}
        
        
            df_stats = pd.DataFrame(df_stats)
            print('Average stats for the 30 iterations')
            print()
            display(df_stats)
        else:
            df_stats = {'Train_accuracy' : [np.mean(accuracy_train)], 'Test_accuracy' : [np.mean(accuracy_test)], 'f1_score_train' : [np.mean(f1_score_train)], 'f1_score_test' : [np.mean(f1_score_test)],
                    'AUC_train' : [np.mean(auc_train)], 'AUC_test':[np.mean(auc_test)], 'Precision_train' : [np.mean(precision_train)],'Precision_test':[np.mean(precision_test)], 
                    'Recall_train':[np.mean(recall_train)],'Recall_test':[np.mean(recall_test)]}
            df_stats = pd.DataFrame(df_stats)
            display(df_stats)

l1_svc()

# using the best C to run the model on complete data
l1_svc(best_c=[0.1])

def get_label_data(state):
    x_train,y_train,x_test,y_test = get_data(42)

    df_train = pd.concat([x_train,y_train],axis=1)

    class_1 = df_train[df_train['diagnosis']==1]
    class_0 = df_train[df_train['diagnosis']==0]

    x_label_1 , x_unlabel_1 = train_test_split(class_1,test_size=0.5,random_state=state,shuffle=True)
    x_label_0 , x_unlabel_0 = train_test_split(class_0,test_size=0.5,random_state=state,shuffle=True)

    x_label = pd.concat([x_label_1,x_label_0],axis=0)
    x_unlabel = pd.concat([x_unlabel_1,x_unlabel_0],axis=0)

    x_label.reset_index(drop=True,inplace=True)
    x_unlabel.reset_index(drop=True,inplace=True)

    x_unlabel.drop('diagnosis',axis=1,inplace=True)

    return x_label,x_unlabel,x_test,y_test

def semi_svc(best_c=None,find_best_c=False,stats=False):
    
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


    for i in range(1,31):
        penalty_scale = np.logspace(-1,8,20)
            
        x_label, x_unlabel,x_test,y_test = get_label_data(i)

        # label partition 
        x_train = x_label.iloc[:,:30]
        y_train = x_label.iloc[:,30:]

        scale = SS()
        x_train = scale.fit_transform(x_train)
        x_test = scale.transform(x_test)
        x_unlabel = scale.transform(x_unlabel)

        x_train = pd.DataFrame(x_train)
        x_test = pd.DataFrame(x_test)
        x_unlabel = pd.DataFrame(x_unlabel)

        if find_best_c == True:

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

# calling the function with train data
k_means_spectral_model(type='train',run='kmeans')

# performing the same of test data
k_means_spectral_model(type='test',run='kmeans')

k_means_spectral_model(find_gamma=True)

k_means_spectral_model(type='train',run='spectral',best_gamma=0.01)

k_means_spectral_model(type='test',run='spectral',best_gamma=0.01)

print('Stats for supervised')
l1_svc(best_c=[0.1],stats=True)
print()
print('Stats for semisupervised')
semi_svc(best_c=[0.1],stats=True)
print()
print('Stats for unsupervised Kmeans Training')
k_means_spectral_model(type='train',run='kmeans',stats=True)
print()
print('Stats for unsupervised Kmeans Testing')
k_means_spectral_model(type='test',run='kmeans',stats=True)
print()
print('Stats for unsupervised Spectral Training')
k_means_spectral_model(type='train',run='spectral',best_gamma=0.01,stats=True)
print()
print('Stats for unsupervised Spectral Testing')
k_means_spectral_model(type='test',run='spectral',best_gamma=0.01,stats=True)

df = pd.read_csv('../data/data_banknote_authentication.txt',header=None,
                 names=['feature_1','feature_2','feature_3','feature_4','class'])

df.shape

# splitting the test and train data randomly

random = np.random.choice(1372,472,replace=False)

df_test = df.iloc[random]
df_test.reset_index(drop=True,inplace=True)

df_train = df.iloc[~df.index.isin(random)]
df_train.reset_index(drop=True,inplace=True)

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

# finding maximum and minimum of the C value

large = [10**i for i in range(0,5)]
small = [10**i for i in range(-5,0)]

print('Large C value range')
passive_active_learn(large,best_c=True)
print()

print('Small C value range')
passive_active_learn(small,best_c=True)

c_range = np.linspace(0.1,1,20)

C_value = passive_active_learn(c_range,best_c=True)

print('Best C obtained is =', C_value)

passive_active_learn(C_value,best_c=False,type='passive')

passive_active_learn(C_value,best_c=False,type='active')

passive_stats = passive_active_learn(C_value,best_c=False,type='passive',stat_average=True)

passive_stats

active_stats = passive_active_learn(C_value,best_c=False,type='active',stat_average=True)

active_stats

plt.figure(figsize=(10,6))



plt.plot(active_stats['samples'],active_stats['average_test_error'],label='active learning')
plt.plot(passive_stats['samples'],passive_stats['average_test_error'],label='passive leaning')
plt.ylabel('Test errors')
plt.xlabel('Data samples')
plt.legend()
plt.show()
