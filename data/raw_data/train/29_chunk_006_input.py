best_k = 6
logp_10 = [round(value, 1) for value in np.arange(0.1, 1.1, 0.1)]
p_values = [float(np.power(10, value)) for value in logp_10]
print('Logp to base 10 values = ', logp_10)
print('P Values = ', p_values)

best_test_error_log = []
train_error_log = []
for p_value in p_values:
    model_log = knn(n_neighbors=best_k, p=p_value)
    model_log.fit(x_train, y_train)
    best_test_error_log.append(1 - accuracy_score(y_test, model_log.predict(x_test)))
    train_error_log.append(1 - accuracy_score(y_train, model_log.predict(x_train)))

min_test_error_at_p_log = min(best_test_error_log)
p_values_for_least_error = [p for p, error in zip(p_values, best_test_error_log) if error == min_test_error_at_p_log]
print('Least Test error using multiple p values = ', min_test_error_at_p_log)
print('P values at minimum test error =', p_values_for_least_error)

best_train_error_log = []
for p_value in p_values_for_least_error:
    model_knn = knn(n_neighbors=best_k, p=p_value)
    model_knn.fit(x_train, y_train)
    best_train_error_log.append(1 - accuracy_score(y_train, model_knn.predict(x_train)))
print('Train Errors = ', best_train_error_log)
print('P values =', p_values_for_least_error)
print(' The best P value is = ', p_values_for_least_error[0])
print(' The best Log10(p) is = ', math.log10(p_values_for_least_error[0]))
