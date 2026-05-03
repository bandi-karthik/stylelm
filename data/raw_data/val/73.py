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

df_train.isna().sum()

df_test.isna().sum()

df_train.shape

df_test.shape

df_cv = {}
for i in df_train.columns:
    if i!='class':
        cv = np.std(df_train[i]) / np.mean(df_train[i])
        df_cv[i] = [cv]
df_cv = pd.DataFrame(df_cv).T
df_cv.columns = ['cv_value']
df_cv

print('Feture correlations are as below')
print()
df_train[df_cv.index].corr().style

plt.figure(figsize=(40,40))
plt.title('Correlation Plot')
sns.heatmap(df_train[df_cv.index].corr())
plt.show()

# sorting the df_cv and picking the top (170)**0.5

df_cv = df_cv.sort_values(by='cv_value',ascending=False)
df_cv_top = df_cv.head(round(np.sqrt(170)))

df_cv_top

df_cv_top.shape

# scatterplots 

sns.pairplot(data=df_train[df_cv_top.index].sample(1000))
plt.show()

# boxplots

plt.figure(figsize=(10,5))
sns.boxplot(data=df_train[df_cv_top.index]).set(yscale='log')
#.set_yticks([i for i in np.linspace(0,2,5)])
plt.title('Box plot of 13 top CV')
plt.show()

print(df_train['class'].value_counts())
print()
print('1 is positive, 0 is negative')

print(df_test['class'].value_counts())
print()
print('1 is positive, 0 is negative')

# setting bootstrap to True as RFC is a bootstrap technique 
RFC = RandomForestClassifier(bootstrap=True,oob_score=True)

# training data
x_train = df_train.iloc[:,1:]
y_train = df_train.iloc[:,0]

#testing data
x_test = df_test.iloc[:,1:]
y_test = df_test.iloc[:,0]

RFC.fit(x_train,y_train) 

y_train_pred = RFC.predict(x_train)

y_test_pred = RFC.predict(x_test)

print('OOB_Score is =', RFC.oob_score_)

print('Accuracy score for train set is =', accuracy_score(y_train,y_train_pred))

cm_train = confusion_matrix(y_train,y_train_pred)
plt.figure(figsize=(6,5))
sns.heatmap(cm_train,annot=True,fmt='g')
plt.title('Train Confusion Matrix')
plt.show()

# Train ROC and it's score
y_train_proba = RFC.predict_proba(x_train)
y_train_proba = y_train_proba[:,1]

fpr_train, tpr_train, threshold_train = roc_curve(y_train,y_train_proba)

print()
print()
roc_train_score = roc_auc_score(y_train,y_train_proba)
print('ROC_AUC train Score = ',roc_train_score)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_train,tpr_train)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Train ROC')
plt.legend()
plt.show()

# as we know that accuracy + missclassifcation = 1
print('Miscalssification Rate of train set =', round(1-accuracy_score(y_train,y_train_pred),7))

print('OOB_Score is =', RFC.oob_score_)

print('Accuracy score for test set is =', accuracy_score(y_test,y_test_pred))

cm_test = confusion_matrix(y_test,y_test_pred)
plt.figure(figsize=(6,5))
sns.heatmap(cm_test,annot=True,fmt='g')
plt.title('Test Confusion Matrix')
plt.show()

# Test ROC and it's score
y_test_proba = RFC.predict_proba(x_test)
y_test_proba = y_test_proba[:,1]

fpr_test, tpr_test, threshold_test = roc_curve(y_test,y_test_proba)

print()
print()
roc_test_score = roc_auc_score(y_test,y_test_proba)
print('ROC_AUC test Score = ',roc_test_score)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_test,tpr_test)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('test ROC')
plt.legend()
plt.show()

# as we know that accuracy + missclassifcation = 1
print('Miscalssification Rate of test set =', round(1-accuracy_score(y_test,y_test_pred),7))

print('OOB Error for RFC =', 1-RFC.oob_score_)

print('Test set Error =', 1-accuracy_score(y_test,y_test_pred))

print()
print('ROC_AUC train Score = ',roc_train_score)
print()
print('ROC_AUC test Score = ',roc_test_score)
plt.figure(figsize=(6,5))
plt.plot(fpr_test,tpr_test)
plt.plot(fpr_train,tpr_train)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Train and Test ROC')
plt.legend()
plt.show()

print('Total Number of Trees generated = ', len(RFC.estimators_))

# checking the first tree 
print('First Tree')
plt.figure(figsize=(15,8))
plot_tree(RFC.estimators_[0])
plt.show()

RFC_balance = RandomForestClassifier(bootstrap=True,class_weight='balanced',oob_score=True)

# training data
x_train_balance = df_train.iloc[:,1:]
y_train_balance = df_train.iloc[:,0]

#testing data
x_test_balance = df_test.iloc[:,1:]
y_test_balance = df_test.iloc[:,0]

RFC_balance.fit(x_train_balance,y_train_balance) 

y_train_pred_balance = RFC_balance.predict(x_train_balance)

y_test_pred_balance = RFC_balance.predict(x_test_balance)

print('OOB_Score is (balanced model) =', RFC_balance.oob_score_)

print('Accuracy score for train set is (baanced model) =', accuracy_score(y_train_balance,y_train_pred_balance))

cm_train_balance = confusion_matrix(y_train_balance,y_train_pred_balance)
plt.figure(figsize=(6,5))
sns.heatmap(cm_train_balance,annot=True,fmt='g')
plt.title('Train Confusion Matrix (balanced model)')
plt.show()

# Train ROC and it's score
y_train_proba_balance = RFC_balance.predict_proba(x_train_balance)
y_train_proba_balance = y_train_proba_balance[:,1]

fpr_train_balance, tpr_train_balance, threshold_train_balance = roc_curve(y_train_balance,y_train_proba_balance)

print()
print()
roc_train_score_balance = roc_auc_score(y_train_balance,y_train_proba_balance)
print('ROC_AUC train Score = ',roc_train_score_balance)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_train_balance,tpr_train_balance)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Train ROC (balanced)')
plt.legend()
plt.show()

print('Miscalssification Rate of Train set =', round(1-accuracy_score(y_train_balance,y_train_pred_balance),7))

print('OOB_Score is (balanced model) =', RFC_balance.oob_score_)

print('Accuracy score for test set is (baanced model) =', accuracy_score(y_test_balance,y_test_pred_balance))

cm_test_balance = confusion_matrix(y_test_balance,y_test_pred_balance)
plt.figure(figsize=(6,5))
sns.heatmap(cm_test_balance,annot=True,fmt='g')
plt.title('test Confusion Matrix (balanced model)')
plt.show()

# test ROC and it's score
y_test_proba_balance = RFC_balance.predict_proba(x_test_balance)
y_test_proba_balance = y_test_proba_balance[:,1]

fpr_test_balance, tpr_test_balance, threshold_test_balance = roc_curve(y_test_balance,y_test_proba_balance)

print()
print()
roc_test_score_balance = roc_auc_score(y_test_balance,y_test_proba_balance)
print('ROC_AUC test Score = ',roc_test_score_balance)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_test_balance,tpr_test_balance)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('test ROC (balanced)')
plt.legend()
plt.show()

print('Miscalssification Rate of test set =', round(1-accuracy_score(y_test_balance,y_test_pred_balance),7))

print('OOB Error for RFC =', 1-RFC_balance.oob_score_)

print('Test set Error =', 1-accuracy_score(y_test_balance,y_test_pred_balance))

# Tried doing multi variable split 

# def lr_model_best_alpha(x,y,k): # building the 
#     features_left = []
#     best_model = LogisticRegression(penalty='l1',solver='liblinear',C=k).fit(x,y)
#     features_left.append(x.columns[list(best_model.coef_ !=0)])
#     return features_left

# def lr_model(considered_features): # only perform for the set of features
#     best_lasso = 0 # will be reassigned below
#     x = df_train[considered_features]
#     y = df_train['class']
#     lasso_set = [0.01, 0.05, 0.07, 0.08, 0.1, 0.2] # time consuimng so not using the log values and using small set 
#     model = LogisticRegressionCV(penalty='l1',solver='liblinear',Cs=lasso_set,cv=5,scoring='accuracy',n_jobs=-1).fit(x,y)
#     best_lasso = model.C_[0]
#     print('best lasso is = ', best_lasso)
#     for_features = lr_model_best_alpha(x,y,best_lasso)
#     print('left out features = ', for_features)

# lr_model(list(df_train.iloc[:,1:]))

# initializing the indepednet and depdednt data , not compensated date for imbalance
x_train_normal = df_train.iloc[:,1:]
y_train_normal = df_train.iloc[:,0]
x_test_normal = df_test.iloc[:,1:]
y_test_normal = df_test.iloc[:,0]


def xgb_class(x_train,y_train,x_test,y_test):
    xgb_accuracy = []
    xgb_lasso = []
    for i in [i for i in np.logspace(-1,1,50)]:
        #print(i)
        xgb_1 = XGBC(objective='binary:logistic' ,alpha=i,random_state=42)
        skf = StratifiedKFold(shuffle=True,n_splits=5,random_state=42) # as the classes are imbalanced , maianitng the same proportion
        cross_xgb = cross_validate(xgb_1,x_train,y_train,cv=skf,scoring='accuracy')
        
        xgb_accuracy.append(np.mean(cross_xgb['test_score']))
        xgb_lasso.append(i)

    # fitting the model for best lasso hypermparameter
    best_alpha = xgb_lasso[np.argmax(xgb_accuracy)]
    print('best accuracy of cross validation =',  xgb_accuracy[np.argmax(xgb_accuracy)])
    print('Best alpha values = ', best_alpha)

    xgb = XGBC(objective='binary:logistic',alpha=best_alpha,random_state=42).fit(x_train,y_train)

    print()
    print('---------- Training Results -------------')
    print()
    
    # Training Results
    y_train_pred = xgb.predict(x_train) # train predict 

    # Train accuracy score
    print('Accuracy score for train set is =', accuracy_score(y_train,y_train_pred))
    print('Train Error =', round(Decimal(1- accuracy_score(y_train,y_train_pred)),7))

    # Train confusion matrix
    cm_train = confusion_matrix(y_train,y_train_pred)
    plt.figure(figsize=(6,5))
    sns.heatmap(cm_train,annot=True,fmt='g')
    plt.title('Train Confusion Matrix')
    plt.show()

    # ROC Auc Train
    y_train_proba = xgb.predict_proba(x_train)
    y_train_proba = y_train_proba[:,1]
    
    fpr_train, tpr_train, threshold_train = roc_curve(y_train,y_train_proba)
    
    print()
    print()
    roc_train_score = roc_auc_score(y_train,y_train_proba)
    print('ROC_AUC train Score = ',roc_train_score)
    print()
    plt.figure(figsize=(6,5))
    plt.plot(fpr_train,tpr_train)
    plt.plot([0,1],[0,1],label='optimal classifier')
    plt.xlabel('Flase Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1,1],[1,1],label='TH = 0',c='r')
    plt.scatter([0,0],[0,0], label='TH = 1',c='g')
    plt.title('Train ROC')
    plt.legend()
    plt.show()

    print()
    print('---------- Testing Results -------------')
    print()

    # Test Results
    y_test_pred = xgb.predict(x_test) # test predict

    # Test Accuracy Score 
    print('Accuracy score for Test set is =', accuracy_score(y_test,y_test_pred))
    print('Test Error =', round(Decimal(1- accuracy_score(y_test,y_test_pred)),7))

    # Test Confusion matrix
    cm_test = confusion_matrix(y_test,y_test_pred)
    plt.figure(figsize=(6,5))
    sns.heatmap(cm_test,annot=True,fmt='g')
    plt.title('Test Confusion Matrix')
    plt.show()
    

    # ROC Auc Test
    y_test_proba = xgb.predict_proba(x_test)
    y_test_proba = y_test_proba[:,1]
    
    fpr_test, tpr_test, threshold_test = roc_curve(y_test,y_test_proba)
    
    print()
    print()
    roc_test_score = roc_auc_score(y_test,y_test_proba)
    print('ROC_AUC test Score = ',roc_test_score)
    print()
    plt.figure(figsize=(6,5))
    plt.plot(fpr_test,tpr_test)
    plt.plot([0,1],[0,1],label='optimal classifier')
    plt.xlabel('Flase Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.scatter([1,1],[1,1],label='TH = 0',c='r')
    plt.scatter([0,0],[0,0], label='TH = 1',c='g')
    plt.title('test ROC')
    plt.legend()
    plt.show()
    
    
xgb_class(x_train_normal,y_train_normal,x_test_normal,y_test_normal)

# handling the imbalance data

sample_smote = SMOTE(random_state=len(df_train))
x_train_smote , y_train_smote = sample_smote.fit_resample(x_train_normal,y_train_normal) # did not touch the test set.

# performing the same as 1 E using the upsampled data

xgb_class(x_train_smote,y_train_smote,x_test_normal,y_test_normal)

print('average of probabailties is =', np.mean([0.1, 0.15,0.2,0.2,0.55,0.6,0.6,0.65,0.7,0.75]))

x1 = [3,2,4,1,2,4,4]
x2 = [4,2,4,4,1,3,1]
y  = ['red','red','red','red','blue','blue','blue']

sns.scatterplot(x=x1,y=x2,hue=y,palette=['red','blue'])
plt.show()


seperate_line =[]

for i in range(len(x1)):
    seperate_line.append(abs(x1[i]-0.5))
sns.scatterplot(x=x1,y=x2,hue=y,palette=['red','blue'])
plt.plot(x1,seperate_line,label='Hyperplane')
plt.scatter(x1,seperate_line)
plt.legend()
plt.show()

sns.scatterplot(x=x1,y=x2,hue=y,palette=['red','blue'])
plt.plot(x1,seperate_line,label='Hyperplane')
plt.scatter(x1,seperate_line)
plt.plot(x1,[i+0.5 for i in seperate_line],label= 'Margin')
plt.plot(x1,[i-0.5 for i in seperate_line],label = 'Margin')

# support vectors
sv_1 = [2,2,4,4]
sv_2 = [2,1,4,3]
plt.scatter(sv_1,sv_2,marker = '>',c='black',label='support vecotrs')
plt.legend()
plt.show()

sns.scatterplot(x=x1,y=x2,hue=y,palette=['red','blue'])
plt.plot(x1,[i*1.1 for i in seperate_line],label='Hyperplane')
plt.legend()
plt.show()

sns.scatterplot(x=x1,y=x2,hue=y,palette=['red','blue'])
sns.scatterplot(x=[2.5],y=[1],c='red')
plt.show()
