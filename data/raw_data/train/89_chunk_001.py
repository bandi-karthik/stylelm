import numpy as np
import pandas as pd
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import warnings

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

def split_data(split_count):

    split_dict = {}
    initial_columns = ['min','max','mean','median','std','1stquartile','3rdquartile']
    for i in initial_columns:
        for j in range(1,6*split_count+1):
            split_dict[str(i)+str(j)] = [np.nan]
    
    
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
        # allowing duplicates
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
