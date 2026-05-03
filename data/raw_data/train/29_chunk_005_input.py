used_k_manhattan = list(range(1, 197, 5))
train_errors_manhattan, test_errors_at_manhattan = evaluate_knn_over_k_values(
    x_train, y_train, x_test, y_test, used_k_manhattan, p=1
)
best_accurancy_at_manhattan = [1 - error for error in test_errors_at_manhattan]
min_test_error_manhattan = min(test_errors_at_manhattan)
k_values_for_manhattan = [k for k, error in zip(used_k_manhattan, test_errors_at_manhattan) if error == min_test_error_manhattan]

print('Lowest Test Error using Manhattan is = ', min_test_error_manhattan)
print(test_errors_at_manhattan)
print(best_accurancy_at_manhattan)
print('K values = ', k_values_for_manhattan)

training_error_for_obtainedk = []
for k_value in [6, 11, 26]:
    model_manhattan_train = knn(n_neighbors=k_value, p=1)
    model_manhattan_train.fit(x_train, y_train)
    training_error_for_obtainedk.append(1 - accuracy_score(y_train, model_manhattan_train.predict(x_train)))
print('Train erros for 6,11,26 k values = ', training_error_for_obtainedk)

plt.plot(k_values_for_manhattan, [min_test_error_manhattan] * len(k_values_for_manhattan), c='g', label='Test Error')
plt.plot(k_values_for_manhattan, training_error_for_obtainedk, c='r', label='Train Error')
plt.xlabel('Increasing K values')
plt.ylabel('Error')
plt.title('Train Vs Test error for K=6,11,26')
plt.legend()
plt.show()
print('Best K* Value using p=1(Manhattan) = ', k_values_for_manhattan[0])
