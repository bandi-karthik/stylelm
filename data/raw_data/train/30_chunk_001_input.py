import copy
import itertools
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as LR
from sklearn.preprocessing import PolynomialFeatures, MinMaxScaler
from sklearn.metrics import mean_squared_error as mse
from sklearn.neighbors import KNeighborsRegressor as knr


def load_power_plant_data(path):
    return pd.read_excel(path, sheet_name=0)


def run_initial_eda(dataframe):
    print(dataframe.isna().sum())
    print(dataframe.isnull().sum())
    print(dataframe.shape)
    sns.pairplot(dataframe, kind='scatter')
    plt.show()
    sns.pairplot(dataframe, x_vars=dataframe.iloc[:, :4], y_vars='PE', kind='scatter', hue='PE')
    sns.pairplot(dataframe, hue='PE')


df = load_power_plant_data('../data/CCPP/Folds5x2_pp.xlsx')
run_initial_eda(df)
