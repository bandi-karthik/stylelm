def print_binary_metrics(confusion):
    true_positive = confusion[1, 1]
    false_positive = confusion[0, 1]
    false_negative = confusion[1, 0]
    true_negative = confusion[0, 0]

    true_positive_rate = true_positive / (true_positive + false_negative)
    true_negative_rate = true_negative / (true_negative + false_positive)
    precision = true_positive / (true_positive + false_positive)

    print('True Positive Rate is =', true_positive_rate)
    print('True Negative rate is =', true_negative_rate)
    print('F1_score is ', f1_score(y_test, y_test_pred))
    print('Precision is ', precision)
    print(classification_report(y_test, y_test_pred))


def best_test_error_for_training_size(train_dataframe, size):
    class_zero = train_dataframe[train_dataframe['class'] == 0].head(int(size / 3))
    class_one = train_dataframe[train_dataframe['class'] == 1].head(int(size - (size / 3)))
    sampled_train = pd.concat([class_zero, class_one], axis=0).reset_index(drop=True)
    sampled_x = sampled_train.iloc[:, 0:6]
    sampled_y = sampled_train.iloc[:, 6]
    errors = []
    for k_value in range(1, size, 5):
        model = knn(n_neighbors=k_value, metric='euclidean')
        model.fit(sampled_x, sampled_y)
        errors.append(1 - accuracy_score(y_test, model.predict(x_test)))
    return min(errors)


print_binary_metrics(confusion)
train_set_size = list(range(10, 220, 10))
best_test_error_rate = [best_test_error_for_training_size(df_train, size) for size in train_set_size]
plt.plot(train_set_size, best_test_error_rate, color='black', label='Learning Curve')
plt.xlabel('Size of Training Set')
plt.ylabel('Best Test Error')
plt.title('Learning Curve')
plt.legend()
plt.show()
