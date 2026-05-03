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
