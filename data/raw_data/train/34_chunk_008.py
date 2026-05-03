print('Miscalssification Rate of test set =', round(1-accuracy_score(y_test_balance,y_test_pred_balance),7))

print('OOB Error for RFC =', 1-RFC_balance.oob_score_)

print('Test set Error =', 1-accuracy_score(y_test_balance,y_test_pred_balance))

# Tried doing multi variable split 

# def lr_model_best_alpha(x,y,k): # building the 
#     features_left = []
#     best_model = LogisticRegression(penalty='l1',solver='liblinear',C=k).fit(x,y)
#     features_left.append(x.columns[list(best_model.coef_ !=0)])
#     return features_left

# def lr_model(considered_features): # only perform for the set of features
#     best_lasso = 0 # will be reassigned below
#     x = df_train[considered_features]
#     y = df_train['class']
#     lasso_set = [0.01, 0.05, 0.07, 0.08, 0.1, 0.2] # time consuimng so not using the log values and using small set 
#     model = LogisticRegressionCV(penalty='l1',solver='liblinear',Cs=lasso_set,cv=5,scoring='accuracy',n_jobs=-1).fit(x,y)
#     best_lasso = model.C_[0]
#     print('best lasso is = ', best_lasso)
#     for_features = lr_model_best_alpha(x,y,best_lasso)
#     print('left out features = ', for_features)

# lr_model(list(df_train.iloc[:,1:]))

# initializing the indepednet and depdednt data , not compensated date for imbalance
x_train_normal = df_train.iloc[:,1:]
y_train_normal = df_train.iloc[:,0]
x_test_normal = df_test.iloc[:,1:]
y_test_normal = df_test.iloc[:,0]
