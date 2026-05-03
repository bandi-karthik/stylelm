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

# checking for missing values
df.isna().sum()

# randomly taking 70 percent of the data 
# print(0.7*7195)

# train_index = []
# test_index = []

# df_train = df.sample(int(0.7*df.shape[0]))
# train_index = list(df_train.index)

# test_index = [i for i in range(df.shape[0]) if i not in train_index and i not in test_index]

# df_test = df.loc[test_index]
# df_train = df_train.reset_index(drop =True)
# df_test = df_test.reset_index(drop = True)

df_train , df_test = train_test_split(df,train_size=0.7,random_state=42,shuffle=True)

df_train.shape

df_test.shape

df_train
