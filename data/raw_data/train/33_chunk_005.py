df_cc = pd.read_csv('../data/communities.data',header=None,na_values='?',names=feature_names)
df_cc

# splitting the train and test data

df_train = df_cc.iloc[0:1495,:]
df_test = df_cc.iloc[1495:,:]
df_test.reset_index(drop=True,inplace=True)
print('Train size = ',df_train.shape)
print('Test size =',df_test.shape)

# removing the non predictive
df_train=copy.deepcopy(df_train)
df_test=copy.deepcopy(df_test)
df_train.drop(['state','county','community','communityname','fold'],axis=1,inplace=True)

df_test.drop(['state','county','community','communityname','fold'],axis=1,inplace=True)

df_train.isna().sum()

df_test.isna().sum()

# replacing the nan values with mean of the feature

# using normal for loop

# for i in df_training.columns:
#     df_training[i]= df_training[i].fillna(df_training[i].mean())

# using simpleimputer 
impute = SimpleImputer(strategy = 'mean')
df_training = pd.DataFrame(impute.fit_transform(df_train),columns=list(df_train.columns))
df_testing = pd.DataFrame(impute.transform(df_test),columns=list(df_test.columns))

df_train.columns

correlation = pd.concat([df_training,df_testing],ignore_index=True).corr()
plt.figure(figsize=(20,20))
sns.heatmap(correlation)
plt.title('Correlaton plot of the feature')
plt.show()

column_cv = {}
for i in df_training.columns:
    CV = np.std(df_training[i]) / df_training[i].mean()
    column_cv[i] = [float(CV)]
print(column_cv)

# sorting the values on decending to pick the highest CV

df_cv = pd.DataFrame(column_cv).T
df_cv.columns = ['cv_value']
df_cv=df_cv.sort_values(by='cv_value',ascending=False) # descending the values to pick the highest
df_cv_high = df_cv.head(round((128)**0.5)) # picking to top (128)**0.5 features
df_cv_high

# plotting scatter plot
sns.pairplot(data=df_training[df_cv_high.index])
plt.show()
