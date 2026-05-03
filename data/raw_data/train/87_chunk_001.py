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

train_errors_euclidean = []
test_errors_euclidean = []
used_k_euclidean = []
for i in range(1,209):
    used_k_euclidean.append(i)
    model_euclidean = knn(n_neighbors=i,metric='euclidean')
    model_euclidean.fit(x_train,y_train)
    y_train_pred = model_euclidean.predict(x_train)
    y_test_pred = model_euclidean.predict(x_test)
    train_errors_euclidean.append(1-accuracy_score(y_train,y_train_pred))
    test_errors_euclidean.append(1-accuracy_score(y_test,y_test_pred))

plt.figure(figsize=(20,10))
plt.plot(used_k_euclidean,train_errors_euclidean,color='orange',label='Train errors')
plt.plot(used_k_euclidean,test_errors_euclidean,color='blue',label='Test errors')
plt.xlabel('K Values')
plt.gca().invert_xaxis()
plt.title('Train vs Test errors plot for p=2')
plt.ylabel('Error')
plt.legend()
plt.show()

print(f'Minimum Train Error obtained is = {min(train_errors_euclidean)} at k_value = {used_k_euclidean[train_errors_euclidean.index(min(train_errors_euclidean))]}')

# least test error

min_test_error_euclidean = min(test_errors_euclidean)
print('Minimum Test error obtained is =',min_test_error_euclidean)

# checking if any other k is getting the same test error.

k_values_for_euclidean = []
for i in range(len(test_errors_euclidean)):
    if test_errors_euclidean[i] == min_test_error_euclidean:
        k_values_for_euclidean.append(used_k_euclidean[i])
print('K values = ',k_values_for_euclidean)

model_at_k4 = knn(n_neighbors = 4, p=2)
model_at_k4.fit(x_train,y_train)
y_train_pred = model_at_k4.predict(x_train)
y_test_pred = model_at_k4.predict(x_test)

print('Train accuracy of the model at k=4 is ',accuracy_score(y_train,y_train_pred))
print('Test accuracy of the model at k=4 is ',accuracy_score(y_test,y_test_pred))

confusion = confusion_matrix(y_test,y_test_pred)
sns.heatmap(confusion,annot=True, xticklabels=['0', '1'], yticklabels=['0', '1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

# Actual postive , predicted positive
# -- correctly predicted so it will be true and category is 1(positive)
True_Positive = confusion [1,1]

# actual is negative , predicted is positive
# -- incorrectly predicted so it will be true and category is 0(positive)
False_Positive = confusion [0,1]

# actual positive , predicted negative
# -- incorrectly predicted so it will be false and category is 0(negative)
False_Negative = confusion [1,0]

# actual neagtive , predicted negative
# -- correctly predicted so it will be true and category is 0(negative)
True_Negative = confusion [0,0]

# true positive rate is the total positives predicted in the positive category
# correctly predicted divided by sum of incorrect and correctly predicted in the category of 1
true_positive_rate = (True_Positive/ (True_Positive+False_Negative))
print('True Positive Rate is =',true_positive_rate)

# 98.5 percent of the 1 class labeled records are correctly predicted

# similarly true negative rate is the total negative predicted in the negative category

true_negative_rate = (True_Negative/(True_Negative+False_Positive))
print('True Negative rate is =',true_negative_rate)

# 83.3 percent of the 0 class labeled records are correctly predicted

print('F1_score is ',f1_score(y_test,y_test_pred))

# precision is the percentage measure positive values predicted in total positive values
print('Precision is ', (True_Positive/(True_Positive+False_Positive)))

print(classification_report(y_test,y_test_pred))

df_train.head(int(10/5))

best_test_error_rate = []
train_set_size=[]

def knn_run (sz):
    initial_test_error_rate=[]
    for k_value in range (1,sz,5):
        size_model = knn(n_neighbors=k_value,metric='euclidean')
        size_model.fit(df_size_x_train, df_size_y_train)
        y_test_pred=size_model.predict(x_test)
        test_accuracy = accuracy_score(y_test,y_test_pred)
        initial_test_error_rate.append(1-test_accuracy)
    best_test_error_rate.append(min(initial_test_error_rate))
    
    
for sz in range(10,220,10): #size 
    df_size_0 = df_train[df_train['class']==0].head(int(sz/3)) # N/3 as class 0
    df_size_1 = df_train[df_train['class']==1].head(int(sz-(sz/3))) #N -N/3 as class 1
    df_size_train = pd.concat([df_size_0,df_size_1],axis=0).reset_index(drop=True)
    df_size_x_train = df_size_train.iloc[:,0:6]
    df_size_y_train = df_size_train.iloc[:,6]
    train_set_size.append(sz)
    # calling the function to build the model on this same size of data
    knn_run(sz)

# print(best_test_error_rate)
# print(train_set_size)
plt.plot(train_set_size,best_test_error_rate,color='black',label='Learning Curve')
plt.xlabel('Size of Training Set')
plt.ylabel('Best Test Error')
plt.title('Learning Curve')
plt.legend()
plt.show()

used_k_manhattan =[] 
test_errors_at_manhattan = []
train_errors_manhattan = []
best_accurancy_at_manhattan=[]
for k_value in range(1,197,5):
    used_k_manhattan.append(k_value)
    model_manhattan = knn(n_neighbors = k_value, p=1)
    model_manhattan.fit(x_train,y_train)
    y_test_pred = model_manhattan.predict(x_test)
    y_train_pred = model_manhattan.predict(x_train)
    test_errors_at_manhattan.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_manhattan.append(1-accuracy_score(y_train,y_train_pred))
    best_accurancy_at_manhattan.append(accuracy_score(y_test,y_test_pred))

# Finding the lowest test error from the test_errors_at_p1 list 

min_test_error_manhattan = min(test_errors_at_manhattan)
print('Lowest Test Error using Manhattan is = ',min_test_error_manhattan) # 0.10999999999999999

print(test_errors_at_manhattan)

print()
print(best_accurancy_at_manhattan)
# finding the equiv K for the lowest test error

#print(test_errors_at_p1.index(lowest_test_error_at_p1))

# checking if any other k is getting the same test error.
k_values_for_manhattan=[]
for i in range(len(test_errors_at_manhattan)):
    if test_errors_at_manhattan[i] == min_test_error_manhattan:
        k_values_for_manhattan.append(used_k_manhattan[i])

# getting the respective K value 

print('K values = ',k_values_for_manhattan)

# finding the training error for these respective K values

training_error_for_obtainedk = []

for i in [6,11,26]:
    model_manhattan_train = knn(n_neighbors=i, p=1)
    model_manhattan_train.fit(x_train,y_train)
    y_train_pred = model_manhattan_train.predict(x_train)
    training_error_for_obtainedk.append(1-accuracy_score(y_train,y_train_pred))
print('Train erros for 6,11,26 k values = ',training_error_for_obtainedk)

# plotting the test errors , train errors at k = 6,11,26

plt.plot(k_values_for_manhattan,[min_test_error_manhattan]*len(k_values_for_manhattan),c='g',label='Test Error')
plt.plot(k_values_for_manhattan,training_error_for_obtainedk,c='r',label='Train Error')
plt.xlabel('Increasing K values')
plt.ylabel('Error')
plt.title('Train Vs Test error for K=6,11,26')
plt.legend()
plt.show()

print('Best K* Value using p=1(Manhattan) = ', k_values_for_manhattan[0])

# knowing that log a to the base b = x 
# from which , a = b to the power of x

# K obtained from the previous case is 6

best_k = 6     # got in manhattan i(A)
#print(np.power(5,2))
logp_10 =[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
p = []

# while max(logp_10)<1:
#     logp_10.append(round(max(logp_10)+0.1,1))

for i in logp_10:
    p.append(float(np.power(10,i)))
print('Logp to base 10 values = ', logp_10)
print('P Values = ', p)

best_test_error_log =[]
train_error_log = []

for p_value in p:
    model_log=knn(n_neighbors=best_k, p=p_value) # k* value obtained above
    model_log.fit(x_train,y_train)
    y_test_pred = model_log.predict(x_test)
    y_train_pred = model_log.predict(x_train)
    best_test_error_log.append(1-accuracy_score(y_test,y_test_pred))
    train_error_log.append(1-accuracy_score(y_train,y_train_pred))

min_test_error_at_p_log = min(best_test_error_log)
print('Least Test error using multiple p values = ', min_test_error_at_p_log)

# checking if multiple p values lead the same test error

p_values_for_least_error = []
for i in range(len(best_test_error_log)):
    if best_test_error_log[i] == min_test_error_at_p_log:
        p_values_for_least_error.append(p[i])

print('P values at minimum test error =', p_values_for_least_error)

best_train_error_log =[]

for p_value in (p_values_for_least_error): # taking training errors only for the p values where test error is least
    model_knn=knn(n_neighbors=best_k, p=p_value)
    model_knn.fit(x_train,y_train)
    y_train_pred = model_knn.predict(x_train)
    best_train_error_log.append(1-accuracy_score(y_train,y_train_pred))
print('Train Errors = ', best_train_error_log)
print('P values =', p_values_for_least_error)

print(' The best P value is = ', p_values_for_least_error[0])
print(' The best Log10(p) is = ', math.log10(p_values_for_least_error[0]))

test_errors_chebyshev = []
train_errors_chebyshev = []
k_chebyshev = []
for k_value in range (1,197,5):
    k_chebyshev.append(k_value)
    model_c = knn(n_neighbors = k_value , p= math.inf)
    model_c.fit(x_train,y_train)
    y_test_pred = model_c.predict(x_test)
    y_train_pred = model_c.predict(x_train)
    test_errors_chebyshev.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_chebyshev.append(1-accuracy_score(y_train,y_train_pred))

# fidning the least test error occurances 
#print(test_errors_chebyshev)
k_values_chebyshev = []
#print(k_chebyshev)
for i in range(len(test_errors_chebyshev)):
    if test_errors_chebyshev[i] == min(test_errors_chebyshev):
        k_values_chebyshev.append(k_chebyshev[i])
print('Best K values for chebyshev = ', k_values_chebyshev)

min_test_errors_chebyshev= min(test_errors_chebyshev)

print('minimum test error chebyshev = ',min_test_errors_chebyshev)

print("The best K value for chebyshev p-> infy is = ", k_values_chebyshev[0])

# from the formula of mahalanobis distance, unroot of transpose of (sample - mean) * inverse matrix of covvarance of (x,y) * (sample -mean)

# finding the covariance of the data
print(np.cov(x_train, rowvar=False).T)
maha_cov = np.cov(x_train, rowvar=False).T

# inverse matrix of covariacne
print(np.linalg.inv(np.cov(x_train,rowvar=False).T))
maha_cov_inv = np.linalg.pinv(maha_cov)

test_errors_mahalanobis = []
train_errors_mahalanobis = []
k_mahalanobis = []

for k_value in range(1,197,5):
    k_mahalanobis.append(k_value)
    model_maha = knn(n_neighbors = k_value , metric='mahalanobis' , metric_params = {'VI' : maha_cov_inv})
    model_maha.fit(x_train,y_train)
    y_test_pred = model_maha.predict(x_test)
    y_train_pred = model_maha.predict(x_train)
    test_errors_mahalanobis.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_mahalanobis.append(1-accuracy_score(y_train,y_train_pred))

print('Minimum Test error is =', min(test_errors_mahalanobis))

print(test_errors_mahalanobis)

multi_k_values_maha = []
for i in range (len(test_errors_mahalanobis)):
    if test_errors_mahalanobis[i] == min(test_errors_mahalanobis):
        multi_k_values_maha.append(k_mahalanobis[i])

print('K values for mahalanobis = ',multi_k_values_maha)

train_errors_maha =[]
for k_value in (1,6):
    y_train_pred = model_maha.predict(x_train)
    train_errors_maha.append(1-accuracy_score(y_train,y_train_pred))
print("Train errors for K 1,6 =", train_errors_maha)

print('The best K using mahalanobis is = ',6)

# rounding the errors to 2 decimals approx
summary_table = pd.DataFrame({'Distane_Metrix' : ['Euclidean','Manhatan','Log','Chebyshev','Mahalanobis'],
                            'Best K value' : [k_values_for_euclidean[0],k_values_for_manhattan[0],k_values_for_manhattan[0],k_values_chebyshev[0],multi_k_values_maha[1]],
                            'Min Test Error' :[round(min_test_error_euclidean,2),round(min_test_error_manhattan,2),round(min_test_error_at_p_log,2),
                                               round(min_test_errors_chebyshev,2),round(min(test_errors_mahalanobis),2)],
                             'P(Metric Value)' : ['2','1',round(3.9810717055349722,2),'infy','inverse cov matrix'],
                             'Least Train Error' : [min(train_errors_euclidean),min(train_errors_manhattan),min(train_error_log),min(train_errors_chebyshev),
                                                   min(train_errors_mahalanobis)]})

summary_table

# we need to do for p =2, p=1 , p=infy 

for p_value in (1,2,math.inf):
    k_values_weight = []
    least_test_errors = []
    for k_values in range (1,197,5):
        k_values_weight.append(k_values)
        model_weight = knn(n_neighbors = k_values , weights='distance', p =p_value)
        model_weight.fit(x_train,y_train) 
        y_test_pred = model_weight.predict(x_test)
        least_test_errors.append(1-accuracy_score(y_test,y_test_pred))

    print('For P value =', p_value)
    for i in range(len(least_test_errors)):
        if least_test_errors[i] == min(least_test_errors):
            print(f'k = {k_values_weight[i]} the test error is {least_test_errors[i]} ')
    print('')

# checking the train errors for the 5 different k got in chebyshev
train_errors_5k = []
for k in range (1,197,5):
    model_5k = knn(n_neighbors=k, weights='distance', p=math.inf)
    model_5k.fit(x_train,y_train)
    y_train_pred = model_5k.predict(x_train)
    train_errors_5k.append(1-accuracy_score(y_train,y_train_pred))
print(train_errors_5k)

# Choosing the K values for chebyshev as 16 as , the other k values might underfit the data and k=16 is far from k=1 reducing the overfit case.
print ('The K value for p =inf , chebyshew is = ',16)

summary_table

print("The least Train error is = ", 0)
