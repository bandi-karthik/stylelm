import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer 
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier 
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import roc_curve, roc_auc_score
from sklearn.tree import plot_tree 
from sklearn.linear_model import  LogisticRegression
from sklearn.model_selection import cross_validate, StratifiedKFold
from xgboost import XGBClassifier as XGBC
from imblearn.over_sampling import SMOTE
from decimal import Decimal

df = pd.read_csv('../data/aps_failure_training_set.csv',skiprows=20,na_values='na')
df_t = pd.read_csv('../data/aps_failure_test_set.csv',skiprows=20,na_values='na')

df.head()

df_t.head()

df.shape

df_t.shape

df.isna().sum()

# converted the class for positie and negative for easier impliment of simpleimputer
print('Positve  is  1')
print('Negative is  0')
df['class'] = df.apply(lambda x: 1 if x['class'] == 'pos' else 0,axis=1)
df_t['class'] = df_t.apply(lambda x: 1 if x['class'] == 'pos' else 0,axis=1)
df['class'] = df['class'].astype(int)
df['class'].unique()

# using SimpleImputer

impute = SimpleImputer(strategy='mean')
df_train = pd.DataFrame(impute.fit_transform(df),columns = df.columns) # filling the train
df_test = pd.DataFrame(impute.transform(df_t),columns=df_t.columns) # using the same transformation to test

df_train.head()

df_test.head()
