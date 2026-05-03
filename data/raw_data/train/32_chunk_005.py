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
