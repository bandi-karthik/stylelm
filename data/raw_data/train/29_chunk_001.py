import pandas as pd
import numpy as np
import math
from sklearn.neighbors import KNeighborsClassifier as knn
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
from sklearn.metrics import f1_score
from sklearn.metrics import classification_report

df = pd.read_csv('../data/vertebral_data/column_2C.dat',sep=r'\s+',names=['pelvic_incidence','pelvic_tilt','lumbar_lordosis_angle',
                                                                                   'sacral_slope','pelvic_radius','degree_spondylolisthesis',
                                                                                   'class'])

df

df.isna().sum()

df['class']

df['class']=df.apply(lambda x : 1 if x['class']=='AB' else 0,axis=1)

df.tail()

df.head()

for i in range(len(df.columns)-1): #excluding the class column as it being the target column
    plt.figure(figsize=(10,2))
    sns.scatterplot(df,x=df.columns[i],y='class',hue='class')
    plt.title(f'Scatter Plot of {df.columns[i]} along the class')
    plt.legend(loc='lower right')
    plt.show()

plt.figure(figsize=(10,6))
sns.pairplot(df,hue='class')
plt.show()

for i in range(len(df.columns)-1): #excluding the class column as it being the target column
    plt.figure(figsize=(5,3))
    #plt.subplot(3,2,i+1)
    sns.boxplot(df,x='class',y=df.columns[i],hue='class')
    #plt.subplot(3,2,i+1)
    plt.title(f'Box Plot of {df.columns[i]} along the class')
    plt.legend(loc='upper center')
    plt.show()
