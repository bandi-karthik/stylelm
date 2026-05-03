df_train.columns

df_test.columns

x_train = df_train.iloc[:,1:5] # exculding dependent variable PE
y_train = df_train.iloc[:,5:6]

x_test = df_test.iloc[:,1:5] # exculding dependent variable PE
y_test = df_test.iloc[:,5:6]

k_values = []
test_errors = []
train_errors = []

for k in range(1,101):
    k_values.append(1/k) # appending 1/k to plot
    model_k = knr(n_neighbors = k)
    model_k.fit(x_train,y_train) 
    
    y_test_pred = model_k.predict(x_test)
    test_errors.append(mse(y_test,y_test_pred))

    y_train_pred = model_k.predict(x_train)
    train_errors.append(mse(y_train,y_train_pred))

mx_test_error = min(test_errors)
print('Min test error : No Scaling =', mx_test_error)

plt.plot(k_values,test_errors,label='Test MSE',c='r')
plt.plot(k_values,train_errors,label ='Train MSE',c='g')
plt.xlabel('Inverted K : 1/K')
plt.ylabel('MSE')
plt.title('No Scaling KNN plot')
plt.legend()
plt.show()

s = MinMaxScaler()

#scaling the values to 0 to 1
x_train_scale = s.fit_transform(x_train)

# using the scaled values on test
x_test_scale = s.transform(x_test)

test_errors_scale =[]
train_errors_scale =[]
for k in range(1,101):
    model_scale = knr(n_neighbors=k)
    model_scale.fit(x_train_scale,y_train)
    
    # test pred
    y_testscale_pred = model_scale.predict(x_test_scale)
    
    #train pred
    y_trainscale_pred = model_scale.predict(x_train_scale)

    test_errors_scale.append(mse(y_test,y_testscale_pred))
    train_errors_scale.append(mse(y_train,y_trainscale_pred))

mx_test_error_scale = min(test_errors_scale)
print('Min test error : with Scaling =',mx_test_error_scale)

plt.plot(k_values,test_errors_scale,label='Test MSE',c='r')
plt.plot(k_values,train_errors_scale,label ='Train MSE',c='g')
plt.xlabel('Inverted K : 1/K')
plt.ylabel('MSE')
plt.title('Scaled KNN plot')
plt.legend()
plt.show()

final_test_summary = pd.DataFrame({'Linear / Linear Refined':[MSE_full_test,MSE_sig_test],
                     'KNN No Scale / Scaled' : [mx_test_error,mx_test_error_scale]})

print('Test Errors of Linear model and KNN')
final_test_summary
