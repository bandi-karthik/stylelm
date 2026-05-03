def best_k_for_metric(k_values, **model_kwargs):
    train_errors, test_errors = evaluate_knn_over_k_values(x_train, y_train, x_test, y_test, k_values, **model_kwargs)
    best_error = min(test_errors)
    best_k_values = [k for k, error in zip(k_values, test_errors) if error == best_error]
    return best_k_values, best_error, train_errors, test_errors


k_chebyshev = list(range(1, 197, 5))
k_values_chebyshev, min_test_errors_chebyshev, train_errors_chebyshev, test_errors_chebyshev = best_k_for_metric(k_chebyshev, p=math.inf)
print('Best K values for chebyshev = ', k_values_chebyshev)
print('minimum test error chebyshev = ', min_test_errors_chebyshev)
print('The best K value for chebyshev p-> infy is = ', k_values_chebyshev[0])

maha_cov = np.cov(x_train, rowvar=False).T
print(maha_cov)
maha_cov_inv = np.linalg.pinv(maha_cov)
k_mahalanobis = list(range(1, 197, 5))
_, test_errors_mahalanobis = evaluate_knn_over_k_values(
    x_train, y_train, x_test, y_test, k_mahalanobis, metric='mahalanobis', metric_params={'VI': maha_cov_inv}
)
multi_k_values_maha = [k for k, error in zip(k_mahalanobis, test_errors_mahalanobis) if error == min(test_errors_mahalanobis)]
print('Minimum Test error is =', min(test_errors_mahalanobis))
print(test_errors_mahalanobis)
print('K values for mahalanobis = ', multi_k_values_maha)
print('The best K using mahalanobis is = ', 6)

summary_table = pd.DataFrame({
    'Distane_Metrix': ['Euclidean', 'Manhatan', 'Log', 'Chebyshev', 'Mahalanobis'],
    'Best K value': [k_values_for_euclidean[0], k_values_for_manhattan[0], k_values_for_manhattan[0], k_values_chebyshev[0], multi_k_values_maha[1]],
    'Min Test Error': [round(min_test_error_euclidean, 2), round(min_test_error_manhattan, 2), round(min_test_error_at_p_log, 2), round(min_test_errors_chebyshev, 2), round(min(test_errors_mahalanobis), 2)],
    'P(Metric Value)': ['2', '1', round(3.9810717055349722, 2), 'infy', 'inverse cov matrix'],
    'Least Train Error': [min(train_errors_euclidean), min(train_errors_manhattan), min(train_error_log), min(train_errors_chebyshev), min(train_errors_mahalanobis)],
})
summary_table
