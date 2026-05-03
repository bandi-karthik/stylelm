print('Miscalssification Rate of Train set =', round(1-accuracy_score(y_train_balance,y_train_pred_balance),7))

print('OOB_Score is (balanced model) =', RFC_balance.oob_score_)

print('Accuracy score for test set is (baanced model) =', accuracy_score(y_test_balance,y_test_pred_balance))

cm_test_balance = confusion_matrix(y_test_balance,y_test_pred_balance)
plt.figure(figsize=(6,5))
sns.heatmap(cm_test_balance,annot=True,fmt='g')
plt.title('test Confusion Matrix (balanced model)')
plt.show()

# test ROC and it's score
y_test_proba_balance = RFC_balance.predict_proba(x_test_balance)
y_test_proba_balance = y_test_proba_balance[:,1]

fpr_test_balance, tpr_test_balance, threshold_test_balance = roc_curve(y_test_balance,y_test_proba_balance)

print()
print()
roc_test_score_balance = roc_auc_score(y_test_balance,y_test_proba_balance)
print('ROC_AUC test Score = ',roc_test_score_balance)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_test_balance,tpr_test_balance)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('test ROC (balanced)')
plt.legend()
plt.show()
