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
