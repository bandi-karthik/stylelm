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
