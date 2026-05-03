# as there are two distinnct 
# the combinations can be yes : yes , no : no, yes : no, no : yes
# converting the data to numerical from categorical objects
df.dtypes
df['temperature'] = df['temperature'].astype(float)
for i in column_names[1:]:
    encoder = LabelEncoder()
    df[i] = encoder.fit_transform(df[i])
df.head()

df.dtypes

# using labelpowereset to convert the multilabel to multiclass

features = df[column_names[:6]]
decisions = df[column_names[6:]]

powerset = LabelPowerset(DTC())
powerset.fit(features,decisions)
tree_model = powerset.classifier

print('The labels are classifed to different clases as =', tree_model.classes_)

# assign the clases accordingly to the combinations 
defined_class = powerset.transform(decisions)
df['defined_class'] = defined_class
df.head()

# assigning the decision name 
# from the above 00 : None , 01 : Inflammation , 10 : Nephritis, 11 : Both
# which equals 1 : None , 1 : Inflammation , 2 : Nephritis , 3 : Both
codes = {0 : 'Neither', 1 : 'Inflammation', 2 : 'Nephritis', 3 : 'Both'} # This is not random, this is from the observation of labelowerset only
df['decsision_name'] = df.apply(lambda x: codes[x.defined_class] ,axis=1)

plt.figure(figsize=(10,6))
plot_tree(tree_model,feature_names=column_names[:6],filled=True,label='all',class_names=df['decsision_name'].unique())
plt.show()
