df.head()

df.head()

df_g = df.groupby(by = df['class'])[['pelvic_incidence','pelvic_tilt']].mean()

df_g

df[df['class']==0].iloc[0:70]

df[df['class']==1].iloc[0:140]

df_train = pd.concat([df[df['class']==0].iloc[0:70],df[df['class']==1].iloc[0:140]],axis=0).reset_index(drop=True)

df_train.shape

df_train.head()

df_test = pd.concat([df[df['class']==0].iloc[70:],df[df['class']==1].iloc[140:]],axis=0).reset_index(drop=True)

df_test.shape

df_test.head()

# using the software package
from sklearn.neighbors import KNeighborsClassifier as knn

x_train = df_train.iloc[:,0:6] # considering the independent columns as x from the train data set

y_train = df_train.iloc[:,6] # consideting the depenedant variable class as y from the train data set

y_train

x_test = df_test.iloc[:,0:6] # testing data with independent variables

y_test = df_test.iloc[:,6]

y_test
