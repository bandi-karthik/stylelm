x_train = df_train.iloc[:, 1:5]
y_train = df_train.iloc[:, 5:6]
x_test = df_test.iloc[:, 1:5]
y_test = df_test.iloc[:, 5:6]


def evaluate_knn_regression(train_x, train_y, test_x, test_y):
    k_values = []
    test_errors = []
    train_errors = []
    for k in range(1, 101):
        k_values.append(1 / k)
        model = knr(n_neighbors=k)
        model.fit(train_x, train_y)
        test_errors.append(mse(test_y, model.predict(test_x)))
        train_errors.append(mse(train_y, model.predict(train_x)))
    return k_values, train_errors, test_errors


def plot_knn_errors(k_values, train_errors, test_errors, title):
    plt.plot(k_values, test_errors, label='Test MSE', c='r')
    plt.plot(k_values, train_errors, label='Train MSE', c='g')
    plt.xlabel('Inverted K : 1/K')
    plt.ylabel('MSE')
    plt.title(title)
    plt.legend()
    plt.show()


k_values, train_errors, test_errors = evaluate_knn_regression(x_train, y_train, x_test, y_test)
mx_test_error = min(test_errors)
print('Min test error : No Scaling =', mx_test_error)
plot_knn_errors(k_values, train_errors, test_errors, 'No Scaling KNN plot')

scaler = MinMaxScaler()
x_train_scale = scaler.fit_transform(x_train)
x_test_scale = scaler.transform(x_test)
_, train_errors_scale, test_errors_scale = evaluate_knn_regression(x_train_scale, y_train, x_test_scale, y_test)
mx_test_error_scale = min(test_errors_scale)
print('Min test error : with Scaling =', mx_test_error_scale)
plot_knn_errors(k_values, train_errors_scale, test_errors_scale, 'Scaled KNN plot')

final_test_summary = pd.DataFrame({'Linear / Linear Refined': [MSE_full_test, MSE_sig_test], 'KNN No Scale / Scaled': [mx_test_error, mx_test_error_scale]})
print('Test Errors of Linear model and KNN')
final_test_summary
