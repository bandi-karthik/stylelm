import numpy as np
import pandas as pd
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import RFE
from sklearn.feature_selection import RFECV
from sklearn.linear_model import LogisticRegression as LR
from sklearn.model_selection import StratifiedKFold as SKFold
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix as cm
from sklearn.metrics import roc_curve
from sklearn.metrics import roc_auc_score
from imblearn.over_sampling import SMOTE
from sklearn.linear_model import LogisticRegressionCV
import copy
from sklearn.naive_bayes import GaussianNB as GNB
from sklearn.naive_bayes import MultinomialNB as MNB
from sklearn.model_selection import cross_val_score


def load_activity_datasets():
    datasets = ['bending1', 'bending2', 'cycling', 'lying', 'sitting', 'standing', 'walking']
    bending2_dataset4 = pd.read_csv('../data/AReM/bending2/dataset4.csv', skiprows=3, header=1)
    bending2_dataset4.head()
    bending2_dataset4_df = pd.read_csv('../data/AReM/bending2/dataset4.csv', skiprows=3, header=1)
    bending2_dataset4 = copy.deepcopy(bending2_dataset4_df)
    bending2_dataset4.dropna(inplace=True)
    for i in range(len(bending2_dataset4_df)):
        a = bending2_dataset4_df['# Columns: time'].loc[i].rstrip().split(' ')
        b = [float(i) for i in a]
        bending2_dataset4.loc[len(bending2_dataset4)] = b
    bending2_dataset4.shape


load_activity_datasets()
