used_k_manhattan =[] 
test_errors_at_manhattan = []
train_errors_manhattan = []
best_accurancy_at_manhattan=[]
for k_value in range(1,197,5):
    used_k_manhattan.append(k_value)
    model_manhattan = knn(n_neighbors = k_value, p=1)
    model_manhattan.fit(x_train,y_train)
    y_test_pred = model_manhattan.predict(x_test)
    y_train_pred = model_manhattan.predict(x_train)
    test_errors_at_manhattan.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_manhattan.append(1-accuracy_score(y_train,y_train_pred))
    best_accurancy_at_manhattan.append(accuracy_score(y_test,y_test_pred))

# Finding the lowest test error from the test_errors_at_p1 list 

min_test_error_manhattan = min(test_errors_at_manhattan)
print('Lowest Test Error using Manhattan is = ',min_test_error_manhattan) # 0.10999999999999999

print(test_errors_at_manhattan)

print()
print(best_accurancy_at_manhattan)
# finding the equiv K for the lowest test error

#print(test_errors_at_p1.index(lowest_test_error_at_p1))

# checking if any other k is getting the same test error.
k_values_for_manhattan=[]
for i in range(len(test_errors_at_manhattan)):
    if test_errors_at_manhattan[i] == min_test_error_manhattan:
        k_values_for_manhattan.append(used_k_manhattan[i])

# getting the respective K value 

print('K values = ',k_values_for_manhattan)

# finding the training error for these respective K values

training_error_for_obtainedk = []

for i in [6,11,26]:
    model_manhattan_train = knn(n_neighbors=i, p=1)
    model_manhattan_train.fit(x_train,y_train)
    y_train_pred = model_manhattan_train.predict(x_train)
    training_error_for_obtainedk.append(1-accuracy_score(y_train,y_train_pred))
print('Train erros for 6,11,26 k values = ',training_error_for_obtainedk)

# plotting the test errors , train errors at k = 6,11,26

plt.plot(k_values_for_manhattan,[min_test_error_manhattan]*len(k_values_for_manhattan),c='g',label='Test Error')
plt.plot(k_values_for_manhattan,training_error_for_obtainedk,c='r',label='Train Error')
plt.xlabel('Increasing K values')
plt.ylabel('Error')
plt.title('Train Vs Test error for K=6,11,26')
plt.legend()
plt.show()

print('Best K* Value using p=1(Manhattan) = ', k_values_for_manhattan[0])
