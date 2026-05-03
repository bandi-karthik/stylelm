import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.neighbors import KNeighborsClassifier as knn
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, classification_report

FEATURE_COLUMNS = [
    'pelvic_incidence', 'pelvic_tilt', 'lumbar_lordosis_angle',
    'sacral_slope', 'pelvic_radius', 'degree_spondylolisthesis',
]


def load_vertebral_data(path):
    dataframe = pd.read_csv(path, sep=r'\s+', names=FEATURE_COLUMNS + ['class'])
    dataframe['class'] = dataframe['class'].map(lambda label: 1 if label == 'AB' else 0)
    return dataframe


def plot_feature_relationships(dataframe):
    for column_name in FEATURE_COLUMNS:
        plt.figure(figsize=(10, 2))
        sns.scatterplot(dataframe, x=column_name, y='class', hue='class')
        plt.title(f'Scatter Plot of {column_name} along the class')
        plt.legend(loc='lower right')
        plt.show()

    plt.figure(figsize=(10, 6))
    sns.pairplot(dataframe, hue='class')
    plt.show()

    for column_name in FEATURE_COLUMNS:
        plt.figure(figsize=(5, 3))
        sns.boxplot(dataframe, x='class', y=column_name, hue='class')
        plt.title(f'Box Plot of {column_name} along the class')
        plt.legend(loc='upper center')
        plt.show()


df = load_vertebral_data('../data/vertebral_data/column_2C.dat')
print(df.isna().sum())
df.head()
df.tail()
plot_feature_relationships(df)
