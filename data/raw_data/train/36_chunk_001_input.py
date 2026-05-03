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


def plot_roc_evaluation():
    columns = ['id', 'diagnosis']
    for i in range(1, 31):
        columns.append(str('feature_') + str(i))
    df = pd.read_csv('../data/wdbc.data', names=columns)
    df['diagnosis'].unique()

    def get_data(state, full_data=False):
        class_m = df[df['diagnosis'] == 'M']
        y_train_m = df[df['diagnosis'] == 'M']['diagnosis']
        class_m = class_m.iloc[:, 2:]
        class_b = df[df['diagnosis'] == 'B']
        class_b = class_b.iloc[:, 2:]
        df_train_m, df_test_m = train_test_split(class_m, test_size=0.2, random_state=state, shuffle=True)
        df_train_b, df_test_b = train_test_split(class_b, test_size=0.2, random_state=state, shuffle=True)
        df_train_b['diagnosis'] = 'B'
        df_test_b['diagnosis'] = 'B'
        df_train_m['diagnosis'] = 'M'
        df_test_m['diagnosis'] = 'M'
        df_train = pd.concat([df_train_m, df_train_b], axis=0)
        df_test = pd.concat([df_test_m, df_test_b], axis=0)
        df_train.reset_index(drop=True, inplace=True)
        df_test.reset_index(drop=True, inplace=True)
        label = {'M': 1, 'B': 0}
        df_train['diagnosis'] = df_train['diagnosis'].apply(lambda x: label[x] if x else x)
        df_test['diagnosis'] = df_test['diagnosis'].apply(lambda x: label[x] if x else x)
        x_train = df_train.iloc[:, :30]
        y_train = df_train.iloc[:, 30:]
        x_test = df_test.iloc[:, :30]
        y_test = df_test.iloc[:, 30:]
        if full_data == True:
            return (df_train, df_test)
        else:
            return (x_train, y_train, x_test, y_test)


plot_roc_evaluation()
