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


def train_smote_balanced_classifier():
    df = pd.read_csv('../data/Anuran Calls (MFCCs)/Frogs_MFCCs.csv')
    df.head()
    df.shape
    df.isna().sum()
    df_train, df_test = train_test_split(df, train_size=0.7, random_state=42, shuffle=True)
    df_train.shape
    df_test.shape
    df_train


train_smote_balanced_classifier()
