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

datasets = ['bending1','bending2','cycling','lying','sitting','standing','walking']

bending2_dataset4 = pd.read_csv('../data/AReM/bending2/dataset4.csv',skiprows=3,header=1)
bending2_dataset4.head()

bending2_dataset4_df = pd.read_csv('../data/AReM/bending2/dataset4.csv',skiprows=3,header=1)
bending2_dataset4 = copy.deepcopy(bending2_dataset4_df)
bending2_dataset4.dropna(inplace=True)
for i in range(len(bending2_dataset4_df)):
    a= bending2_dataset4_df['# Columns: time'].loc[i].rstrip().split(' ')
    b=[float(i) for i in a]
    bending2_dataset4.loc[len(bending2_dataset4)]= b

bending2_dataset4.shape

training_sets = []
testing_sets = []
AERM_test = pd.DataFrame(columns = bending2_dataset4.columns)
AERM_train = pd.DataFrame(columns= bending2_dataset4.columns)

AERM_test.dropna(axis=1,how='all',inplace=True)
AERM_train.dropna(axis=1,how='all',inplace=True)

print('Individual Test and Train Dataset names')
print()
for dataset in datasets:

    sample_df = pd.read_csv('../data/AReM/' +dataset+ '/' + 'dataset1'+'.csv',
                                 skiprows=3,header=1,nrows=1)
    
    dummy_test = sample_df
    dummy_train = sample_df
    
    files = 0

    if dataset=='bending1':
        files=7

    elif dataset=='bending2':
        files=6

    else:
        files=15

    for file_count in range(1,files+1):
        current_row = []

        if dataset=='bending2' and file_count==4 : # bending2/dataset4
            current_df= bending2_dataset4
        else:
            current_df = pd.read_csv('../data/AReM/' +dataset+ '/' + 'dataset'+str(file_count)+'.csv',
                                 skiprows=3,header=1,usecols = [0,1,2,3,4,5,6])
            
        #splitting the test and train data accordingly
        
        if dataset in ('bending1','bending2') and file_count in (1,2):
            dummy_test = pd.concat([dummy_test,current_df],axis=0,ignore_index=True)
        elif dataset in ('bending1','bending2') and file_count not in (1,2):
            dummy_train = pd.concat([dummy_train,current_df],axis=0,ignore_index=True)
        elif dataset in datasets[2:] and file_count in (1,2,3):
            dummy_test = pd.concat([dummy_test,current_df],axis=0,ignore_index=True)
        else:
            dummy_train = pd.concat([dummy_train,current_df],axis=0,ignore_index=True)

    
    # assigning the data individualy

    dummy_test.drop(index=0,inplace=True)
    dummy_train.drop(index=0,inplace=True)
    dummy_test.reset_index(drop=True,inplace=True)
    dummy_train.reset_index(drop=True,inplace=True)

    print([dataset+'_test', dataset+'_train'])
    globals()[dataset+'_test'] = copy.deepcopy(dummy_test)
    globals()[dataset+'_train'] = copy.deepcopy(dummy_train)

    training_sets.append(dataset+'_train')
    testing_sets.append(dataset+'_test')
    
    AERM_test=pd.concat([AERM_test,dummy_test],axis=0,ignore_index=True)
    AERM_train=pd.concat([AERM_train,dummy_train],axis=0,ignore_index=True)

print()
print('Full Test and train datasets')
print()
print(['AERM_test', 'AERM_train'])
print()

print('Testing  set = AERM_test ',AERM_test.shape)
print('Training set = AERM_train ',AERM_train.shape)

warnings.simplefilter(action='ignore', category=FutureWarning)

time_series = []
def split_data(split_count):
    global time_series
    time_series = []
    split_dict = {}
    initial_columns = ['min','max','mean','median','std','1stquartile','3rdquartile']
    for i in initial_columns:
        for j in range(1,6*split_count+1):
            split_dict[str(i)+'_'+str(j)] = [np.nan]
    
    
    # adding label_class column which tells the class like bending, cycling, etc
    # adding test_train column, which categorize the test adn train sample
    split_dict['label_class'] = np.nan
    split_dict['test_train'] = np.nan
    df_split_features = pd.DataFrame(split_dict)
    df_split_features.dropna(inplace=True)
    
    # reading the datasets (88 instances) one by one
    
    for dataset in datasets:
        files = 0
    
        if dataset=='bending1':
            files=7
    
        elif dataset=='bending2':
            files=6
    
        else:
            files=15
    
        for file_count in range(1,files+1):
            current_row = []
            
            if dataset=='bending2' and file_count==4 : # bending2/dataset4
                current_df= bending2_dataset4
            else:
                current_df = pd.read_csv('../data/AReM/' +dataset+ '/' + 'dataset'+str(file_count)+'.csv',
                                     skiprows=3,header=1,usecols = [0,1,2,3,4,5,6])
                
            all_dataframes = np.array_split(current_df,split_count)
            # going through all the split dataframes
            for s in all_dataframes:
                current_dataframe = pd.DataFrame(s)
                
                df_desc=current_dataframe.describe()
                #renaming the index names accordingly
                df_desc.rename(index={'50%':'median','25%':'1stquartile','75%':'3rdquartile'},inplace=True)
                for column in initial_columns:
                    for i in range(6):
                    # skipping the first column(time) with iloc[1:]
                        a=df_desc.iloc[:,1:].loc[str(column)].iloc[i]
                        
                        current_row.append(float(a))

                        
            current_row.append(dataset)
            if file_count in [1,2] and dataset in ['bending1','bending2']:
                current_row.append('test')
            elif file_count in [1,2,3] and dataset not in ['bending1','bending2']:
                current_row.append('test')
            else:
                current_row.append('train')
            df_split_features.loc[len(df_split_features)] = current_row

    # added for homework4 : caliculating time_series
    
    for i in range(0,split_count):
        time_series = time_series + [(6*i)+x for x in [1,2,6]]
    return df_split_features

df_time_features = split_data(1)

# adding a instance column which shows the number of datset         
df_time_features.insert(0,'Instance' ,df_time_features.index+1)

df_time_features

df_time_features.columns

lower_limits = {}
upper_limits = {}

feature_columns = list(df_time_features.columns)
feature_columns.remove('Instance')
feature_columns.remove('label_class')
feature_columns.remove('test_train')

for feature_column in feature_columns:
    std_sample = []
    for i in range(1000):
        sample_data = np.random.choice(list(df_time_features[feature_column]),len(df_time_features[feature_column]),replace=True)
        std_sample.append(float(sample_data.std()))
    lower_limits[feature_column] = [float(np.percentile(std_sample,5))] 
    upper_limits[feature_column] = [float(np.percentile(std_sample,95))]

# converting the dictinaries to dataframes

df_lower_limits = pd.DataFrame(lower_limits)
df_upper_limits = pd.DataFrame(upper_limits)
df_confidence = pd.concat([df_lower_limits,df_upper_limits],axis=0).reset_index(drop=True)

# changing rows to columns and vice versa
df_confidence = df_confidence.T
df_confidence.rename(columns={0:'Lower_Limit',1:'Upper_Limit'},inplace=True)
df_confidence

# joining the std and limits into one dataframe

df_confidence= pd.concat([pd.DataFrame(df_time_features[feature_columns].describe().loc['std']),df_confidence],axis=1)

df_confidence

plt.figure(figsize=(17,8))

# getting a dummy range for fill_between
# categorical x axis to numbers
for i in range(len(df_confidence.index)):
    plt.fill_between([i-0.35,i+0.35],df_confidence['Lower_Limit'].iloc[i],df_confidence['Upper_Limit'].iloc[i],alpha=0.3,color='green') 
#sns.scatterplot(x=df_confidence.index,y=df_confidence['std'],color='black',marker = '>',label='std')
sns.scatterplot(x=df_confidence.index,y=df_confidence['Upper_Limit'],color = 'red', label='upper_Limit')
sns.scatterplot(x=df_confidence.index,y=df_confidence['Lower_Limit'],color = 'blue', label='lower_Limit')
plt.xticks(rotation=60)

# changing the x values back to categorical
plt.xticks(np.arange(len(df_confidence.index)),df_confidence.index)
plt.title('Bootstrap Cofidence Interval of Features')
plt.xlabel('Features')
plt.ylabel('Confidence Interval')
plt.show()

# taking copy of time features to make bending as a unique category
df_time_features = split_data(1)
df_bending = copy.deepcopy(df_time_features)

# label_class as 1 for bending and rest are 0
df_bending.label_class = df_bending.apply(lambda x : 1 if x.label_class in ['bending1','bending2'] else 0,axis=1)

df_bending.head()

# taking features of mean, median, std
time_features =['mean','median','std'] # from C (iv)
features_3 = []
for i in df_bending.iloc[:,0:len(df_bending.columns)-2]: # excluding not required columns
    if  int(i[i.index('_')+1:]) in time_series and i[:i.index('_')] in time_features:
        features_3.append(i)

print(features_3)

df_bending_train = df_bending[df_bending['test_train']=='train']
df_bending_train.reset_index(drop=True,inplace=True)
df_bending_train

plt.figure(figsize=(17,8))
features_3_label = features_3 + ['label_class']
sns.pairplot(df_bending_train[features_3_label],x_vars=df_bending_train[features_3],y_vars=df_bending_train[features_3],
             hue='label_class',palette={1 : 'green', 0 :'pink'})
plt.show()

# callingsplit_data with 2 , so that I get traning set divided into two, that is 12 features for each time series but instances will be 88

df_time_features_2 = split_data(2)

df_bending_2 = copy.deepcopy(df_time_features_2)

# label_class as 1 for bending and rest are 0
df_bending_2.label_class = df_bending_2.apply(lambda x : 1 if x.label_class in ['bending1','bending2'] else 0,axis=1)

# taking the features of mean, median, std
features_split2 = []
for i in df_bending_2.iloc[:,1:len(df_bending_2.columns)-2]: # excluding not required columns
    if int(i[i.index('_')+1:]) in time_series and i[:i.index('_')] in time_features:
        features_split2.append(i)

print(features_split2)
print()

df_bending_train_2 = df_bending_2[df_bending_2['test_train']=='train']
df_bending_train_2.reset_index(drop=True,inplace=True)
df_bending_train_2

plt.figure(figsize=(17,8))
features_split_label = features_split2 + ['label_class']
sns.pairplot(df_bending_train_2[features_split_label],x_vars=df_bending_train_2[features_split2],y_vars=df_bending_train_2[features_split2],
             hue='label_class',palette={1 : 'green', 0 :'pink'})
plt.show()

def breaks_20(p): 
    l_p_values = {}
    l_cv_scores = {}
    
    for l in range(p,p+1):
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_range = df_time_features_range[df_time_features_range['test_train']=='train'] # picking the train sets
        df_time_features_range.reset_index(drop=True,inplace=True) 
        df_time_features_range['label_class'] = df_time_features_range.apply(lambda x:1 if x.label_class in ['bending1','bending2'] else 0,axis=1)
        
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']
        
        x = df_time_features_range[features_range[:len(features_range)-1]]
        y = df_time_features_range['label_class']

        s = StandardScaler()
        x_scale = s.fit_transform(x)
        
        # total train observations are 69
        # we hardly have 9 bending (class 1) compared to other classes which are 60 observations
        # clear inbalance in data.
            
        # using RFECV with cv 5
        
        cv_required = 5
        folds = SKFold(cv_required,shuffle=True,random_state=69) 
        #folds = SKFold(cv_required,shuffle=False)

        # setting c to high, to ignore the L2 penlty, if at all present
        model = LR(max_iter=1000,solver='lbfgs',C=1e10) 
        eliminate = RFECV(estimator=model, step=1,cv=folds,scoring='accuracy')
        eliminate.fit(x_scale,y)
            
        parameters_count = len(x.columns[eliminate.support_])
        accuracy_scores = float(round(np.max(eliminate.cv_results_['mean_test_score']),4))
        
        
        print('l = ' + str(l) + ' , ' +  'parameters = ' + str(parameters_count) +' , '+ 'CV_accuracy_score = '+str(accuracy_scores))
        
        l_p_values[l] = list(x.columns[eliminate.support_])
        l_cv_scores[l] = accuracy_scores

    return model, x_scale, y, l_p_values[l],s
        
for i in range(1,21):
    breaks_20(i)

# using the above choosen L value in getting the train dataframe
split = 20
df_train = split_data(split)
df_train = df_train[df_train['test_train'] == 'train']
df_train.reset_index(drop=True,inplace=True)
df_train['label_class'] = df_train.apply(lambda x : 1 if x['label_class'] in ['bending1','bending2'] else 0,axis=1)

# getting my model
model,x_train,y_train,values,model_s = breaks_20(split) # best obtained pair split
print()
# getting the parameters of level 20
print(values)

# selecting the same n number of features which we got above
x_train = df_train[values]
y_train = df_train['label_class']

model_new = model.fit(x_train,y_train)
y_pred = model_new.predict(x_train)

print()
print("Accuracy_score =", accuracy_score(y_train,y_pred))
print()
confusion = cm(y_train,y_pred)
plt.figure(figsize=(6,4))
sns.heatmap(confusion,annot=True)
plt.title('Confusion metrics')
plt.ylabel('True values')
plt.xlabel('Predicted')
plt.show()

# ROC curve : Area under curve

# instead of binary, getting the probabilities of the values 

y_prob = model_new.predict_proba(x_train)
# the graph is always FPR vs TPR

# taking for class 1, which is being positive
y_prob = y_prob[:,1]
fpr , tpr, thresholds = roc_curve(y_train,y_prob) 

print()
print()
roc_score = roc_auc_score(y_train,y_prob)
print('ROC_AUC Score = ',roc_score)
print()
plt.figure(figsize=(6,4))
plt.plot(fpr,tpr)
plt.plot([0,1],[0,1],label='optimal classifier',linestyle='dotted')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Train ROC')
plt.legend()
plt.show()

# building Logistic regression LR model of P values and parameters

x_lr = df_train[values]
y_lr = df_train['label_class']

s = StandardScaler()
x_lr = s.fit_transform(x_lr)

x_lr = sm.add_constant(x_lr) 

model_LR = sm.Logit(y_lr,x_lr).fit(maxiter=1000,method='lbfgs')

print(model_LR.summary())

df_test = split_data(split)
df_test = df_test[df_test['test_train']=='test'] # using test data
df_test.reset_index(drop=True,inplace=True)
df_test['label_class'] = df_test.apply(lambda x : 1 if x.label_class in ['bending1','bending2'] else 0, axis=1)

x_test = df_test[values]
y_test = df_test['label_class']

x_test = model_s.fit_transform(x_test)

# using my model
model_test = model.fit(x_test,y_test)

y_test_pred = model_test.predict(x_test)
print()
print("Accuracy_score = ",accuracy_score(y_test,y_test_pred))
print()
confusion_test = cm(y_test,y_test_pred)
plt.figure(figsize=(6,4))
sns.heatmap(confusion_test, annot=True)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

def data_sampled(i):
    for l in range(i,i+1):
        
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_range = df_time_features_range[df_time_features_range['test_train']=='train'] # picking the train sets
        df_time_features_range.reset_index(drop=True,inplace=True) 
        df_time_features_range['label_class'] = df_time_features_range.apply(lambda x:1 if x.label_class in ['bending1','bending2'] else 0,axis=1)
        
        
        
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']
        
        x = df_time_features_range[features_range[:len(features_range)-1]]
        y = df_time_features_range['label_class']
        
        s = StandardScaler()
        x_scale = s.fit_transform(x)
    
        # handiling inbalace data
        over_sample = SMOTE(random_state=len(df_time_features_range))
        x_train_samp , y_train_samp = over_sample.fit_resample(x_scale,y)
        
        
        # total train observations are 69
        # we hardly have 9 bending (class 1) compared to other classes which are 60 observations
        # clear inbalance in data.
            
        cv_required = 5
        folds = SKFold(cv_required,shuffle=True,random_state=42)
            
        # setting C to high, to remove l2 penalty, if at all present
        model = LR(max_iter=1000,solver='lbfgs',C=1e10)
        eliminate = RFECV(estimator=model, step=1,cv=folds,scoring='accuracy')
        eliminate.fit(x_train_samp,y_train_samp)
            
        parameters_count = len(x.columns[eliminate.support_])
        accuracy_scores = float(round(np.max(eliminate.cv_results_['mean_test_score']),4))
        
        
        print('l = ' + str(l) + ' , ' +  'parameters = ' + str(parameters_count) +' , '+ 'CV_accuracy_score = '+str(accuracy_scores))

        return model, list(x.columns[eliminate.support_]) , x_train_samp, y_train_samp, s
        
for j in range(1,21):
    data_sampled(j)

# getting the dataset, model from the function with best pair
split_smote = 12
model_sm, features_used,x_train,y_train,model_smo_s = data_sampled(split_smote)

model_train = model_sm.fit(x_train,y_train)
y_train_pred = model_train.predict(x_train)
print()
print('Accuracy Score Train Sampled =', accuracy_score(y_train,y_train_pred))
print()
confusion_train = cm(y_train,y_train_pred)
plt.figure(figsize=(6,4))
sns.heatmap(confusion_train,annot=True)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# sampled train data ROC

y_train_prob = model_train.predict_proba(x_train)

fpr_train, tpr_train, thresholds = roc_curve(y_train,y_train_prob[:,1])

print()
print('ROC_AUC Score =', roc_auc_score(y_train,y_train_prob[:,1]))
print()
plt.figure(figsize=(6,4))
plt.plot(fpr_train,tpr_train)
plt.plot([0,1],[0,1],label='optimal classifier',linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Train ROC')
plt.legend()
plt.show()

# On test set
df_test = split_data(split_smote)
df_test = df_test[df_test['test_train']=='test'] # using test data
df_test.reset_index(drop=True,inplace=True)
df_test['label_class'] = df_test.apply(lambda x : 1 if x.label_class in ['bending1','bending2'] else 0, axis=1)
x_test = df_test[features_used]
y_test = df_test['label_class']

x_test = model_smo_s.fit_transform(x_test)


model_test = model_sm.fit(x_test,y_test)

y_test_pred = model_test.predict(x_test)

print()
print('Accuracy Score of Test Sampiling =', accuracy_score(y_test,y_test_pred))
print()
confusion_test_samp = cm(y_test,y_test_pred)
plt.figure(figsize=(6,4))
sns.heatmap(confusion_test_samp,annot=True)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# ROC of Test data

y_test_prob = model_test.predict_proba(x_test)

fpr_test, tpr_test ,t = roc_curve(y_test,y_test_prob[:,1])

print()
print('ROC_AUC Score =', roc_auc_score(y_test,y_test_prob[:,1]))
print()
plt.figure(figsize=(6,4))
plt.plot(fpr_test,tpr_test)
plt.plot([0,1],[0,1],label='optimal classifier',linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Test ROC')
plt.legend()
plt.show()

for l in range(1,21):
    
        
    df_time_features_range = split_data(l) # calling the function to get split data
    df_time_features_range = df_time_features_range[df_time_features_range['test_train']=='train'] # picking the train sets
    df_time_features_range.reset_index(drop=True,inplace=True) 
    df_time_features_range['label_class'] = df_time_features_range.apply(lambda x:1 if x.label_class in ['bending1','bending2'] else 0,axis=1)
    
    # taking only the considered features : mean, median, std
    features_range = []
    
    for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
            features_range.append(i)
    features_range = features_range + ['label_class']
    
    x = df_time_features_range[features_range[:len(features_range)-1]]
    y = df_time_features_range['label_class']

    # scaling the data for faster converge
    s = StandardScaler()
    x_scale = s.fit_transform(x)

    model_l1 = LogisticRegressionCV(penalty='l1', solver='liblinear',max_iter=1000,cv=5,scoring='accuracy',random_state=42).fit(x_scale,y)
    y_pred = model_l1.predict(x_scale)

    print('l = ' + str(l) + ', ' + 'Accuracy_Score is ' + str(accuracy_score(y,y_pred)))

def l1_multi(i):
    for l in range(i,i+1):
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_train = copy.deepcopy(df_time_features_range)
        df_time_features_test = copy.deepcopy(df_time_features_range)
        df_time_features_train = df_time_features_train[df_time_features_train['test_train']=='train'] # picking the train sets
        df_time_features_train.reset_index(drop=True,inplace=True)
        df_time_features_test = df_time_features_test[df_time_features_test['test_train']=='test'] # picking the test sets
        df_time_features_test.reset_index(drop=True,inplace=True)
        label_codes = {'bending1':1,'bending2':1,'cycling':2,'lying':3,'sitting':4,'standing':5,'walking':6}
        df_time_features_train['label_class'] = df_time_features_train.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        df_time_features_test['label_class'] = df_time_features_test.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        # taking only the considered features : mean, median, std
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']

        
        x = df_time_features_train[features_range[:len(features_range)-1]]
        y = df_time_features_train['label_class']
        x_test = df_time_features_test[features_range[:len(features_range)-1]]
        y_test = df_time_features_test['label_class']
        

        cv_sk = SKFold(5,shuffle=True,random_state=42)

    
        model_l1 = LogisticRegressionCV(penalty='l1',solver='saga',max_iter=10000,multi_class='multinomial',cv=cv_sk).fit(x,y)
        y_pred = model_l1.predict(x_test)
   
    
        print('l = ' + str(l) + ', ' + 'Accuracy_Score is ' + str(round(accuracy_score(y_test,y_pred),4)) + ', Test Error is ' + str(round(1-accuracy_score(y_test,y_pred),4)))

        return model_l1, x,y,x_test, y_test

for i in range(1,21):
    l1_multi(i)

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = l1_multi(5) # best L obtained

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_train_full)

confusion_full = cm(y_train_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_train_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('L1 Pen Multinomial Train ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = l1_multi(5) # best L obtained

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_test_full)

confusion_full = cm(y_test_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_test_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('L1 Pen Multinomial Test ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()

def G_bayes(i):
    for l in range(i,i+1):
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_train = copy.deepcopy(df_time_features_range)
        df_time_features_test = copy.deepcopy(df_time_features_range)
        df_time_features_train = df_time_features_train[df_time_features_train['test_train']=='train'] # picking the train sets
        df_time_features_train.reset_index(drop=True,inplace=True)
        df_time_features_test = df_time_features_test[df_time_features_test['test_train']=='test'] # picking the test sets
        df_time_features_test.reset_index(drop=True,inplace=True)
        label_codes = {'bending1':1,'bending2':1,'cycling':2,'lying':3,'sitting':4,'standing':5,'walking':6}
        df_time_features_train['label_class'] = df_time_features_train.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        df_time_features_test['label_class'] = df_time_features_test.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        # taking only the considered features : mean, median, std
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']
        
        x = df_time_features_train[features_range[:len(features_range)-1]]
        y = df_time_features_train['label_class']
        x_test = df_time_features_test[features_range[:len(features_range)-1]]
        y_test = df_time_features_test['label_class']

        cv_kf = SKFold(5,shuffle=True,random_state=42) 
    
        model_gnb = GNB()
        cv_score = cross_val_score(estimator=model_gnb,X=x,y=y,cv=cv_kf,scoring='accuracy')
        cv_score = cv_score.mean()
    
        print('l = ' + str(l) + ', ' + 'Score is ' + str(round(cv_score,4)) + ', Test Error is ' + str(round(1-cv_score,4)))

        return model_gnb, x,y,x_test, y_test

for i in range(1,21):
    G_bayes(i)

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = G_bayes(1)

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_train_full)

confusion_full = cm(y_train_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_train_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Gaussian NB Train ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = G_bayes(1)

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_test_full)

confusion_full = cm(y_test_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_test_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Gaussian NB Test ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()

def Multi_bayes(i):
    for l in range(i,i+1):
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_train = copy.deepcopy(df_time_features_range)
        df_time_features_test = copy.deepcopy(df_time_features_range)
        df_time_features_train = df_time_features_train[df_time_features_train['test_train']=='train'] # picking the train sets
        df_time_features_train.reset_index(drop=True,inplace=True)
        df_time_features_test = df_time_features_test[df_time_features_test['test_train']=='test'] # picking the test sets
        df_time_features_test.reset_index(drop=True,inplace=True)
        label_codes = {'bending1':1,'bending2':1,'cycling':2,'lying':3,'sitting':4,'standing':5,'walking':6}
        df_time_features_train['label_class'] = df_time_features_train.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        df_time_features_test['label_class'] = df_time_features_test.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        # taking only the considered features : mean, median, std
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']
        
        x = df_time_features_train[features_range[:len(features_range)-1]]
        y = df_time_features_train['label_class']
        x_test = df_time_features_test[features_range[:len(features_range)-1]]
        y_test = df_time_features_test['label_class']
    
        cv_kf = SKFold(5,shuffle=True,random_state=42) 
    
        model_mnb = MNB()
        cv_score = cross_val_score(estimator=model_mnb,X=x,y=y,cv=cv_kf,scoring='accuracy')
        cv_score = cv_score.mean()
   
    
        print('l = ' + str(l) + ', ' + 'Score is ' + str(round(cv_score,4)) + ', Test Error is ' + str(round(1-cv_score,4)))

        return model_mnb, x,y,x_test, y_test

for i in range(1,21):
    Multi_bayes(i)

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = Multi_bayes(14)

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_train_full)

confusion_full = cm(y_train_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_train_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Multinomial NB Train ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()

# getting the information for best L value
model_full_1 , x_train_full, y_train_full,x_test_full,y_test_full = Multi_bayes(14)

model_full = model_full_1.fit(x_train_full,y_train_full)
y_full_pred = model_full.predict(x_test_full)

confusion_full = cm(y_test_full,y_full_pred)
print('confusion Matrix is')
print(confusion_full)
print()
print()
y_full_prob = model_full.predict_proba(x_test_full)

labels = {1:'bending',2:'cycling',3:'lying',4:'sitting',5:'standing',6:'walking'}
fpr_values = {}
tpr_values = {}
auc_scores = {}
for i in range(1,7):
    fpr, tpr, th = roc_curve(y_full_pred==i,y_full_prob[:,i-1])
    fpr_values[labels[i]] = fpr
    tpr_values[labels[i]] = tpr
    auc_scores[labels[i]] = roc_auc_score(y_full_pred==i,y_full_prob[:,i-1])
    


plt.figure(figsize=(10,6))
for i in labels.values():
    plt.plot(fpr_values[i],tpr_values[i],label=str(i) + ' AUC ' + str(round(auc_scores[i],4)))
plt.plot([0,1],[0,1],linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Multinomial NB Test ROC')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend(loc='lower right')
plt.show()
