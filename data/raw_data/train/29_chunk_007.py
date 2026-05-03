test_errors_chebyshev = []
train_errors_chebyshev = []
k_chebyshev = []
for k_value in range (1,197,5):
    k_chebyshev.append(k_value)
    model_c = knn(n_neighbors = k_value , p= math.inf)
    model_c.fit(x_train,y_train)
    y_test_pred = model_c.predict(x_test)
    y_train_pred = model_c.predict(x_train)
    test_errors_chebyshev.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_chebyshev.append(1-accuracy_score(y_train,y_train_pred))

# fidning the least test error occurances 
#print(test_errors_chebyshev)
k_values_chebyshev = []
#print(k_chebyshev)
for i in range(len(test_errors_chebyshev)):
    if test_errors_chebyshev[i] == min(test_errors_chebyshev):
        k_values_chebyshev.append(k_chebyshev[i])
print('Best K values for chebyshev = ', k_values_chebyshev)

min_test_errors_chebyshev= min(test_errors_chebyshev)

print('minimum test error chebyshev = ',min_test_errors_chebyshev)

print("The best K value for chebyshev p-> infy is = ", k_values_chebyshev[0])

# from the formula of mahalanobis distance, unroot of transpose of (sample - mean) * inverse matrix of covvarance of (x,y) * (sample -mean)

# finding the covariance of the data
print(np.cov(x_train, rowvar=False).T)
maha_cov = np.cov(x_train, rowvar=False).T

# inverse matrix of covariacne
print(np.linalg.inv(np.cov(x_train,rowvar=False).T))
maha_cov_inv = np.linalg.pinv(maha_cov)

test_errors_mahalanobis = []
train_errors_mahalanobis = []
k_mahalanobis = []

for k_value in range(1,197,5):
    k_mahalanobis.append(k_value)
    model_maha = knn(n_neighbors = k_value , metric='mahalanobis' , metric_params = {'VI' : maha_cov_inv})
    model_maha.fit(x_train,y_train)
    y_test_pred = model_maha.predict(x_test)
    y_train_pred = model_maha.predict(x_train)
    test_errors_mahalanobis.append(1-accuracy_score(y_test,y_test_pred))
    train_errors_mahalanobis.append(1-accuracy_score(y_train,y_train_pred))

print('Minimum Test error is =', min(test_errors_mahalanobis))

print(test_errors_mahalanobis)

multi_k_values_maha = []
for i in range (len(test_errors_mahalanobis)):
    if test_errors_mahalanobis[i] == min(test_errors_mahalanobis):
        multi_k_values_maha.append(k_mahalanobis[i])

print('K values for mahalanobis = ',multi_k_values_maha)

train_errors_maha =[]
for k_value in (1,6):
    y_train_pred = model_maha.predict(x_train)
    train_errors_maha.append(1-accuracy_score(y_train,y_train_pred))
print("Train errors for K 1,6 =", train_errors_maha)

print('The best K using mahalanobis is = ',6)

# rounding the errors to 2 decimals approx
summary_table = pd.DataFrame({'Distane_Metrix' : ['Euclidean','Manhatan','Log','Chebyshev','Mahalanobis'],
                            'Best K value' : [k_values_for_euclidean[0],k_values_for_manhattan[0],k_values_for_manhattan[0],k_values_chebyshev[0],multi_k_values_maha[1]],
                            'Min Test Error' :[round(min_test_error_euclidean,2),round(min_test_error_manhattan,2),round(min_test_error_at_p_log,2),
                                               round(min_test_errors_chebyshev,2),round(min(test_errors_mahalanobis),2)],
                             'P(Metric Value)' : ['2','1',round(3.9810717055349722,2),'infy','inverse cov matrix'],
                             'Least Train Error' : [min(train_errors_euclidean),min(train_errors_manhattan),min(train_error_log),min(train_errors_chebyshev),
                                                   min(train_errors_mahalanobis)]})

summary_table
