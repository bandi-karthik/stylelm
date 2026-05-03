import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as LR
import itertools
from sklearn.preprocessing import PolynomialFeatures
import copy
from sklearn.metrics import mean_squared_error as mse
from sklearn.neighbors import KNeighborsRegressor as knr
from sklearn.preprocessing import MinMaxScaler

df = pd.read_excel('../data/CCPP/Folds5x2_pp.xlsx',sheet_name=0)

df

df.isna().sum()

df.isnull().sum()

df

df

df.shape

sns.pairplot(df,kind='scatter')
plt.show()

df.head(2)

#taking onnly the independent variables on x axis vs PE on y axis

sns.pairplot(df, x_vars=df.iloc[:,:4],y_vars='PE' ,kind='scatter',hue='PE')

sns.pairplot(df,hue='PE')
