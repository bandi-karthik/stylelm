import pandas as pd
import numpy as np
from skmultilearn.problem_transform import LabelPowerset
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier as DTC
from sklearn.tree import plot_tree, _tree
import matplotlib.pyplot as plt
from sklearn.model_selection import cross_validate
from sklearn.metrics import accuracy_score
import seaborn as sns
from sklearn.impute import SimpleImputer
import seaborn as sns
from sklearn.linear_model import LinearRegression as LR
from sklearn.metrics import mean_squared_error as mse
from sklearn.linear_model import RidgeCV, LassoCV
import copy
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from xgboost import XGBRegressor as XGBR

# as givien in the diagnosis.names 
# we have 8 columns in total, and there are 2 labels 

column_names = ['temperature','nausea','lumbar_pain','urine_pushing','micturition_pains','Burning_itch_swelling_urethra',
                'inflammation_decision','nephritis_decision']

# reading the data
df = pd.read_csv('../data/diagnosis.data',sep='\t',
                 encoding='utf-16',names=column_names)

df.head()

# correcting the temperature format
df['temperature'] = df['temperature'].str.replace(',','.')

# checking the distinct occurances in the decisions
print('inflamation_decision =', df.inflammation_decision.unique())
print('nephritis_decision =', df.nephritis_decision.unique())
