import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.svm import SVC
from sklearn.metrics import hamming_loss, accuracy_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.metrics import classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold as skf
from sklearn.svm import LinearSVC
from imblearn.over_sampling import SMOTE
from sklearn.metrics import confusion_matrix
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import copy
df = pd.read_csv('../data/Anuran Calls (MFCCs)/Frogs_MFCCs.csv')
df.head()
df.shape
df.isna().sum()
train_df, test_df = train_test_split(df, train_size=0.7, random_state=42, shuffle=True)
train_df.shape
test_df.shape
train_df
train_df
results = {}

def svc_model(penalty_scale, kernel_scale, large_small=False, scale=False):
    y_train = train_df[train_df.columns[train_df.columns.isin(['Family', 'Genus', 'Species'])]]
    x_train = train_df[train_df.columns[~train_df.columns.isin(['Family', 'Genus', 'Species'])]]
    y_test = test_df[test_df.columns[test_df.columns.isin(['Family', 'Genus', 'Species'])]]
    x_test = test_df[test_df.columns[~test_df.columns.isin(['Family', 'Genus', 'Species'])]]
    x_train = x_train.drop('RecordID', axis=1)
    x_test = x_test.drop('RecordID', axis=1)
    hamming_loss_train = []
    hamming_loss_test = []
    exact_score_train = []
    exact_score_test = []
    if scale == True:
        sc = StandardScaler()
        x_train = sc.fit_transform(x_train)
        x_test = sc.transform(x_test)
    for i in y_train.columns:
        s_fold = skf(10, shuffle=True, random_state=42)
        model = GridSearchCV(cv=s_fold, estimator=SVC(kernel='rbf', decision_function_shape='ovr'), param_grid={'C': penalty_scale, 'gamma': kernel_scale}, n_jobs=-1)
        model.fit(x_train, y_train[i])
        print(f'For {i}....')
        print()
        print('best pair is', model.best_estimator_)
        print('CV Score is', model.best_score_)
        print()
        if large_small == False:
            best_svc = model.best_estimator_.fit(x_train, y_train[i])
            y_train_pred = best_svc.predict(x_train)
            y_test_pred = best_svc.predict(x_test)
            train_loss = hamming_loss(y_train[i], y_train_pred)
            test_loss = hamming_loss(y_test[i], y_test_pred)
            train_exact = accuracy_score(y_train[i], y_train_pred)
            test_exact = accuracy_score(y_test[i], y_test_pred)
            print()
            print('Training hamming loss =', train_loss)
            print('Testing haming loss =', test_loss)
            print()
            print('Train Exact score =', train_exact)
            print('Test Exact score =', test_exact)
            print()
            print('Test Classification Report')
            print(classification_report(y_test[i], y_test_pred))
            print('------------------------------------')
            hamming_loss_train.append(train_loss)
            hamming_loss_test.append(test_loss)
            exact_score_train.append(train_exact)
            exact_score_test.append(test_exact)
    if scale == True and large_small == False:
        results['scaled_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['scaled_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['scaled_svc_exact_train'] = [np.mean(exact_score_train)]
        results['scaled_svc_exact_test'] = [np.mean(exact_score_test)]
    elif scale == False and large_small == False:
        results['svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['svc_exact_train'] = [np.mean(exact_score_train)]
        results['svc_exact_test'] = [np.mean(exact_score_test)]
large_values = [10 ** i for i in range(0, 5)]
small_values = [10 ** i for i in range(-5, 0)]
print('Large Value Results')
print()
svc_model(large_values, large_values, large_small=True)
print()
print('--------------------------------------')
print('Small Value Results')
svc_model(small_values, small_values, large_small=True)
penalty_scale = np.logspace(-1, 2, 20)
kernel_scale = np.linspace(0.1, 1, 20)
svc_model(penalty_scale, kernel_scale, large_small=False)
penalty_scale = np.logspace(-1, 2, 20)
kernel_scale = np.linspace(0.1, 1, 20)
svc_model(penalty_scale, kernel_scale, scale=True)

def create_data():
    x_train = train_df[train_df.columns[~train_df.columns.isin(['Family', 'Genus', 'Species'])]]
    y_train = train_df[train_df.columns[train_df.columns.isin(['Family', 'Genus', 'Species'])]]
    y_test = test_df[test_df.columns[test_df.columns.isin(['Family', 'Genus', 'Species'])]]
    x_test = test_df[test_df.columns[~test_df.columns.isin(['Family', 'Genus', 'Species'])]]
    x_train = x_train.drop('RecordID', axis=1)
    x_test = x_test.drop('RecordID', axis=1)
    return (x_train, y_train, x_test, y_test)

def linearsvc(penalty_scale, large_small=False, scale=False, smote=False):
    x_train, y_train, x_test, y_test = create_data()
    hamming_loss_train = []
    hamming_loss_test = []
    exact_score_test = []
    exact_score_train = []
    for i in y_train.columns:
        print('checking', i)
        x_train, y_train, x_test, y_test = create_data()
        if scale == True:
            sc = StandardScaler()
            x_train = sc.fit_transform(x_train)
            x_test = sc.transform(x_test)
        s_fold = skf(10, shuffle=True, random_state=42)
        model = GridSearchCV(cv=s_fold, estimator=LinearSVC(penalty='l1', multi_class='ovr', dual=False, max_iter=50000), param_grid={'C': penalty_scale}, n_jobs=-1)
        model.fit(x_train, y_train[i])
        print(f'For {i}....')
        print()
        print('best pair is', model.best_estimator_)
        print('CV Score is', model.best_score_)
        print()
        y_new = y_train[i]
        if large_small == False:
            if smote == True:
                balance = SMOTE(random_state=len(x_train))
                x_train, y_new = balance.fit_resample(x_train, y_new)
            best_svc = model.best_estimator_.fit(x_train, y_new)
            y_train_pred = best_svc.predict(x_train)
            y_test_pred = best_svc.predict(x_test)
            train_loss = hamming_loss(y_new, y_train_pred)
            test_loss = hamming_loss(y_test[i], y_test_pred)
            train_exact = accuracy_score(y_new, y_train_pred)
            test_exact = accuracy_score(y_test[i], y_test_pred)
            print()
            print('Training hamming loss =', train_loss)
            print('Testing haming loss =', test_loss)
            print()
            print('Train Exact score =', train_exact)
            print('Test Exact score =', test_exact)
            print()
            print('Test Classification Report')
            print(classification_report(y_test[i], y_test_pred, zero_division=1))
            print()
            print('Train Confusion Matrix')
            cm = confusion_matrix(y_new, y_train_pred)
            sns.heatmap(cm, annot=True, fmt='g')
            plt.show()
            print('------------------------------------')
            hamming_loss_train.append(train_loss)
            hamming_loss_test.append(test_loss)
            exact_score_train.append(train_exact)
            exact_score_test.append(test_exact)
    if smote == True:
        results['smote_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['smote_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['smote_svc_exact_train'] = [np.mean(exact_score_train)]
        results['smote_svc_exact_test'] = [np.mean(exact_score_test)]
    else:
        results['l1_svc_hamm_train'] = [np.mean(hamming_loss_train)]
        results['l1_svc_hamm_test'] = [np.mean(hamming_loss_test)]
        results['l1_svc_exact_train'] = [np.mean(exact_score_train)]
        results['l1_svc_exact_test'] = [np.mean(exact_score_test)]
penalty_scale = np.logspace(-1, 2, 20)
linearsvc(penalty_scale, scale=True)
linearsvc(penalty_scale, scale=True, smote=True)
results_df = pd.DataFrame(results).T
results_df.columns = ['Average scores']
results_df
k_values = []
si_values = []
x_kmeans = df.iloc[:, :-4]
y_kmeans = df[['Family', 'Genus', 'Species']]
for item in range(2, 51):
    k_values.append(item)
    model_kmeans = KMeans(n_clusters=item, random_state=42)
    model_kmeans.fit(x_kmeans)
    label = model_kmeans.predict(x_kmeans)
    si = silhouette_score(x_kmeans, label)
    si_values.append(float(si))
best_k = k_values[np.argmax(si_values)]
print()
print('Best K found using silhouette is =', best_k)
print()
plt.figure(figsize=(10, 8))
plt.plot(k_values, si_values)
plt.xlabel('K values')
plt.ylabel('Si values')
plt.show()
x_kmeans = df.iloc[:, :-4]
y_kmeans = df[['Family', 'Genus', 'Species']]

def monte_majority(simulate, score=False, avg_score=False):
    avg_hamm_dist = []
    avg_hamm_loss = []
    avg_hamm_score = []
    for i in range(simulate):
        x_cluster = copy.deepcopy(x_kmeans)
        y_cluster = copy.deepcopy(y_kmeans)
        best_kmeans = KMeans(n_clusters=best_k, random_state=i + 1)
        best_kmeans_labels = best_kmeans.fit_predict(x_cluster)
        y_cluster['cluster_id'] = best_kmeans_labels
        hamm_dist = 0
        hamm_loss = 0
        hamm_score = 0
        majority = {}
        for j in range(best_k):
            cluster_df = y_cluster[y_cluster['cluster_id'] == j]
            majority[j] = [str(cluster_df['Family'].mode().iloc[0]), str(cluster_df['Genus'].mode().iloc[0]), str(cluster_df['Species'].mode().iloc[0])]
        majority_labels = pd.DataFrame(majority).T
        majority_labels.reset_index(inplace=True)
        majority_labels.columns = ['cluster_id', 'family_majority', 'genus_majority', 'species_majority']
        if score == True:
            y_cluster = pd.merge(left=y_cluster, right=majority_labels, how='inner', on='cluster_id')
            for idx in y_cluster.index:
                if y_cluster.loc[idx]['Family'] != y_cluster.loc[idx]['family_majority']:
                    hamm_dist = hamm_dist + 1
                if y_cluster.loc[idx]['Genus'] != y_cluster.loc[idx]['genus_majority']:
                    hamm_dist = hamm_dist + 1
                if y_cluster.loc[idx]['Species'] != y_cluster.loc[idx]['species_majority']:
                    hamm_dist = hamm_dist + 1
            hamm_dist = hamm_dist / len(y_cluster)
            hamm_loss = hamm_dist / 3
            hamm_score = 1 - hamm_loss
            if avg_score == False:
                print('------------------------')
                print(f'For run = {i + 1} the majority label of clusters as follows...')
                print()
                display(majority)
                print()
                print('Hamming Distance is =', hamm_dist)
                print('Hamming Loss is =', hamm_loss)
                print('Hamming score is =', hamm_score)
                print()
        avg_hamm_dist.append(hamm_dist)
        avg_hamm_score.append(hamm_score)
        avg_hamm_loss.append(hamm_loss)
    print('Average Hamming Distance is =', np.mean(avg_hamm_dist))
    print('Average Hamming Loss is =', np.mean(avg_hamm_loss))
    print('Average Hamming score is =', np.mean(avg_hamm_score))
    print('Standard Deviation is =', np.std(avg_hamm_dist))
monte_majority(50, score=True)
monte_majority(50, score=True, avg_score=True)
