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
