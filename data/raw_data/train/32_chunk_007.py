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
