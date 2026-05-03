train_errors_euclidean = []
test_errors_euclidean = []
used_k_euclidean = []
for i in range(1,209):
    used_k_euclidean.append(i)
    model_euclidean = knn(n_neighbors=i,metric='euclidean')
    model_euclidean.fit(x_train,y_train)
    y_train_pred = model_euclidean.predict(x_train)
    y_test_pred = model_euclidean.predict(x_test)
    train_errors_euclidean.append(1-accuracy_score(y_train,y_train_pred))
    test_errors_euclidean.append(1-accuracy_score(y_test,y_test_pred))

plt.figure(figsize=(20,10))
plt.plot(used_k_euclidean,train_errors_euclidean,color='orange',label='Train errors')
plt.plot(used_k_euclidean,test_errors_euclidean,color='blue',label='Test errors')
plt.xlabel('K Values')
plt.gca().invert_xaxis()
plt.title('Train vs Test errors plot for p=2')
plt.ylabel('Error')
plt.legend()
plt.show()

print(f'Minimum Train Error obtained is = {min(train_errors_euclidean)} at k_value = {used_k_euclidean[train_errors_euclidean.index(min(train_errors_euclidean))]}')

# least test error

min_test_error_euclidean = min(test_errors_euclidean)
print('Minimum Test error obtained is =',min_test_error_euclidean)

# checking if any other k is getting the same test error.

k_values_for_euclidean = []
for i in range(len(test_errors_euclidean)):
    if test_errors_euclidean[i] == min_test_error_euclidean:
        k_values_for_euclidean.append(used_k_euclidean[i])
print('K values = ',k_values_for_euclidean)

model_at_k4 = knn(n_neighbors = 4, p=2)
model_at_k4.fit(x_train,y_train)
y_train_pred = model_at_k4.predict(x_train)
y_test_pred = model_at_k4.predict(x_test)

print('Train accuracy of the model at k=4 is ',accuracy_score(y_train,y_train_pred))
print('Test accuracy of the model at k=4 is ',accuracy_score(y_test,y_test_pred))

confusion = confusion_matrix(y_test,y_test_pred)
sns.heatmap(confusion,annot=True, xticklabels=['0', '1'], yticklabels=['0', '1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()
