# we need to do for p =2, p=1 , p=infy 

for p_value in (1,2,math.inf):
    k_values_weight = []
    least_test_errors = []
    for k_values in range (1,197,5):
        k_values_weight.append(k_values)
        model_weight = knn(n_neighbors = k_values , weights='distance', p =p_value)
        model_weight.fit(x_train,y_train) 
        y_test_pred = model_weight.predict(x_test)
        least_test_errors.append(1-accuracy_score(y_test,y_test_pred))

    print('For P value =', p_value)
    for i in range(len(least_test_errors)):
        if least_test_errors[i] == min(least_test_errors):
            print(f'k = {k_values_weight[i]} the test error is {least_test_errors[i]} ')
    print('')

# checking the train errors for the 5 different k got in chebyshev
train_errors_5k = []
for k in range (1,197,5):
    model_5k = knn(n_neighbors=k, weights='distance', p=math.inf)
    model_5k.fit(x_train,y_train)
    y_train_pred = model_5k.predict(x_train)
    train_errors_5k.append(1-accuracy_score(y_train,y_train_pred))
print(train_errors_5k)

# Choosing the K values for chebyshev as 16 as , the other k values might underfit the data and k=16 is far from k=1 reducing the overfit case.
print ('The K value for p =inf , chebyshew is = ',16)

summary_table

print("The least Train error is = ", 0)
