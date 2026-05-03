# knowing that log a to the base b = x 
# from which , a = b to the power of x

# K obtained from the previous case is 6

best_k = 6     # got in manhattan i(A)
#print(np.power(5,2))
logp_10 =[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
p = []

# while max(logp_10)<1:
#     logp_10.append(round(max(logp_10)+0.1,1))

for i in logp_10:
    p.append(float(np.power(10,i)))
print('Logp to base 10 values = ', logp_10)
print('P Values = ', p)

best_test_error_log =[]
train_error_log = []

for p_value in p:
    model_log=knn(n_neighbors=best_k, p=p_value) # k* value obtained above
    model_log.fit(x_train,y_train)
    y_test_pred = model_log.predict(x_test)
    y_train_pred = model_log.predict(x_train)
    best_test_error_log.append(1-accuracy_score(y_test,y_test_pred))
    train_error_log.append(1-accuracy_score(y_train,y_train_pred))

min_test_error_at_p_log = min(best_test_error_log)
print('Least Test error using multiple p values = ', min_test_error_at_p_log)

# checking if multiple p values lead the same test error

p_values_for_least_error = []
for i in range(len(best_test_error_log)):
    if best_test_error_log[i] == min_test_error_at_p_log:
        p_values_for_least_error.append(p[i])

print('P values at minimum test error =', p_values_for_least_error)

best_train_error_log =[]

for p_value in (p_values_for_least_error): # taking training errors only for the p values where test error is least
    model_knn=knn(n_neighbors=best_k, p=p_value)
    model_knn.fit(x_train,y_train)
    y_train_pred = model_knn.predict(x_train)
    best_train_error_log.append(1-accuracy_score(y_train,y_train_pred))
print('Train Errors = ', best_train_error_log)
print('P values =', p_values_for_least_error)

print(' The best P value is = ', p_values_for_least_error[0])
print(' The best Log10(p) is = ', math.log10(p_values_for_least_error[0]))
