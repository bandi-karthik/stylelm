def evaluate_knn_over_k_values(x_train, y_train, x_test, y_test, k_values, **model_kwargs):
    train_errors = []
    test_errors = []
    for k_value in k_values:
        model = knn(n_neighbors=k_value, **model_kwargs)
        model.fit(x_train, y_train)
        train_predictions = model.predict(x_train)
        test_predictions = model.predict(x_test)
        train_errors.append(1 - accuracy_score(y_train, train_predictions))
        test_errors.append(1 - accuracy_score(y_test, test_predictions))
    return train_errors, test_errors


def plot_train_test_errors(k_values, train_errors, test_errors, title):
    plt.figure(figsize=(20, 10))
    plt.plot(k_values, train_errors, color='orange', label='Train errors')
    plt.plot(k_values, test_errors, color='blue', label='Test errors')
    plt.xlabel('K Values')
    plt.gca().invert_xaxis()
    plt.title(title)
    plt.ylabel('Error')
    plt.legend()
    plt.show()


used_k_euclidean = list(range(1, 209))
train_errors_euclidean, test_errors_euclidean = evaluate_knn_over_k_values(
    x_train, y_train, x_test, y_test, used_k_euclidean, metric='euclidean'
)
plot_train_test_errors(used_k_euclidean, train_errors_euclidean, test_errors_euclidean, 'Train vs Test errors plot for p=2')
min_test_error_euclidean = min(test_errors_euclidean)
k_values_for_euclidean = [k for k, error in zip(used_k_euclidean, test_errors_euclidean) if error == min_test_error_euclidean]
print(f'Minimum Train Error obtained is = {min(train_errors_euclidean)} at k_value = {used_k_euclidean[train_errors_euclidean.index(min(train_errors_euclidean))]}')
print('Minimum Test error obtained is =', min_test_error_euclidean)
print('K values = ', k_values_for_euclidean)

model_at_k4 = knn(n_neighbors=4, p=2)
model_at_k4.fit(x_train, y_train)
y_train_pred = model_at_k4.predict(x_train)
y_test_pred = model_at_k4.predict(x_test)
print('Train accuracy of the model at k=4 is ', accuracy_score(y_train, y_train_pred))
print('Test accuracy of the model at k=4 is ', accuracy_score(y_test, y_test_pred))
confusion = confusion_matrix(y_test, y_test_pred)
sns.heatmap(confusion, annot=True, xticklabels=['0', '1'], yticklabels=['0', '1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()
