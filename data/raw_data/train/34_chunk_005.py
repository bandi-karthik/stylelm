# Test ROC and it's score
y_test_proba = RFC.predict_proba(x_test)
y_test_proba = y_test_proba[:,1]

fpr_test, tpr_test, threshold_test = roc_curve(y_test,y_test_proba)

print()
print()
roc_test_score = roc_auc_score(y_test,y_test_proba)
print('ROC_AUC test Score = ',roc_test_score)
print()
plt.figure(figsize=(6,5))
plt.plot(fpr_test,tpr_test)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('test ROC')
plt.legend()
plt.show()

# as we know that accuracy + missclassifcation = 1
print('Miscalssification Rate of test set =', round(1-accuracy_score(y_test,y_test_pred),7))

print('OOB Error for RFC =', 1-RFC.oob_score_)

print('Test set Error =', 1-accuracy_score(y_test,y_test_pred))

print()
print('ROC_AUC train Score = ',roc_train_score)
print()
print('ROC_AUC test Score = ',roc_test_score)
plt.figure(figsize=(6,5))
plt.plot(fpr_test,tpr_test)
plt.plot(fpr_train,tpr_train)
plt.plot([0,1],[0,1],label='optimal classifier')
plt.xlabel('Flase Positive Rate')
plt.ylabel('True Positive Rate')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.title('Train and Test ROC')
plt.legend()
plt.show()
