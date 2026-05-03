# building Logistic regression LR model of P values and parameters

x_lr = df_train[values]
y_lr = df_train['label_class']

s = StandardScaler()
x_lr = s.fit_transform(x_lr)

x_lr = sm.add_constant(x_lr) 

model_LR = sm.Logit(y_lr,x_lr).fit(maxiter=1000,method='lbfgs')

print(model_LR.summary())

df_test = split_data(split)
df_test = df_test[df_test['test_train']=='test'] # using test data
df_test.reset_index(drop=True,inplace=True)
df_test['label_class'] = df_test.apply(lambda x : 1 if x.label_class in ['bending1','bending2'] else 0, axis=1)

x_test = df_test[values]
y_test = df_test['label_class']

x_test = model_s.fit_transform(x_test)

# using my model
model_test = model.fit(x_test,y_test)

y_test_pred = model_test.predict(x_test)
print()
print("Accuracy_score = ",accuracy_score(y_test,y_test_pred))
print()
confusion_test = cm(y_test,y_test_pred)
plt.figure(figsize=(6,4))
sns.heatmap(confusion_test, annot=True)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()


def data_sampled(i):
    for l in range(i,i+1):
        
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_range = df_time_features_range[df_time_features_range['test_train']=='train'] # picking the train sets
        df_time_features_range.reset_index(drop=True,inplace=True) 
        df_time_features_range['label_class'] = df_time_features_range.apply(lambda x:1 if x.label_class in ['bending1','bending2'] else 0,axis=1)
        
        
        
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']
        
        x = df_time_features_range[features_range[:len(features_range)-1]]
        y = df_time_features_range['label_class']
        
        s = StandardScaler()
        x_scale = s.fit_transform(x)
    
        # handiling inbalace data
        over_sample = SMOTE(random_state=len(df_time_features_range))
        x_train_samp , y_train_samp = over_sample.fit_resample(x_scale,y)
        
        
        # total train observations are 69
        # we hardly have 9 bending (class 1) compared to other classes which are 60 observations
        # clear inbalance in data.
            
        cv_required = 5
        folds = SKFold(cv_required,shuffle=True,random_state=42)
            
        # setting C to high, to remove l2 penalty, if at all present
        model = LR(max_iter=1000,solver='lbfgs',C=1e10)
        eliminate = RFECV(estimator=model, step=1,cv=folds,scoring='accuracy')
        eliminate.fit(x_train_samp,y_train_samp)
            
        parameters_count = len(x.columns[eliminate.support_])
        accuracy_scores = float(round(np.max(eliminate.cv_results_['mean_test_score']),4))
        
        
        print('l = ' + str(l) + ' , ' +  'parameters = ' + str(parameters_count) +' , '+ 'CV_accuracy_score = '+str(accuracy_scores))

        return model, list(x.columns[eliminate.support_]) , x_train_samp, y_train_samp, s
        
for j in range(1,21):
    data_sampled(j)
