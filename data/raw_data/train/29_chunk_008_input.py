for p_value in (1, 2, math.inf):
    weighted_k_values = []
    weighted_test_errors = []
    for k_value in range(1, 197, 5):
        weighted_k_values.append(k_value)
        model_weight = knn(n_neighbors=k_value, weights='distance', p=p_value)
        model_weight.fit(x_train, y_train)
        weighted_test_errors.append(1 - accuracy_score(y_test, model_weight.predict(x_test)))

    print('For P value =', p_value)
    for k_value, error in zip(weighted_k_values, weighted_test_errors):
        if error == min(weighted_test_errors):
            print(f'k = {k_value} the test error is {error} ')
    print('')

train_errors_5k = []
for k_value in range(1, 197, 5):
    model_5k = knn(n_neighbors=k_value, weights='distance', p=math.inf)
    model_5k.fit(x_train, y_train)
    train_errors_5k.append(1 - accuracy_score(y_train, model_5k.predict(x_train)))
print(train_errors_5k)
print('The K value for p =inf , chebyshew is = ', 16)
summary_table
print('The least Train error is = ', 0)
