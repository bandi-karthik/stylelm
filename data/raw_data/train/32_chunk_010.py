# ROC of Test data

y_test_prob = model_test.predict_proba(x_test)

fpr_test, tpr_test ,t = roc_curve(y_test,y_test_prob[:,1])

print()
print('ROC_AUC Score =', roc_auc_score(y_test,y_test_prob[:,1]))
print()
plt.figure(figsize=(6,4))
plt.plot(fpr_test,tpr_test)
plt.plot([0,1],[0,1],label='optimal classifier',linestyle='dotted')
plt.scatter([1,1],[1,1],label='TH = 0',c='r')
plt.scatter([0,0],[0,0], label='TH = 1',c='g')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Test ROC')
plt.legend()
plt.show()


for l in range(1,21):
    
        
    df_time_features_range = split_data(l) # calling the function to get split data
    df_time_features_range = df_time_features_range[df_time_features_range['test_train']=='train'] # picking the train sets
    df_time_features_range.reset_index(drop=True,inplace=True) 
    df_time_features_range['label_class'] = df_time_features_range.apply(lambda x:1 if x.label_class in ['bending1','bending2'] else 0,axis=1)
    
    # taking only the considered features : mean, median, std
    features_range = []
    
    for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
            features_range.append(i)
    features_range = features_range + ['label_class']
    
    x = df_time_features_range[features_range[:len(features_range)-1]]
    y = df_time_features_range['label_class']

    # scaling the data for faster converge
    s = StandardScaler()
    x_scale = s.fit_transform(x)

    model_l1 = LogisticRegressionCV(penalty='l1', solver='liblinear',max_iter=1000,cv=5,scoring='accuracy',random_state=42).fit(x_scale,y)
    y_pred = model_l1.predict(x_scale)

    print('l = ' + str(l) + ', ' + 'Accuracy_Score is ' + str(accuracy_score(y,y_pred)))


def l1_multi(i):
    for l in range(i,i+1):
            
        df_time_features_range = split_data(l) # calling the function to get split data
        df_time_features_train = copy.deepcopy(df_time_features_range)
        df_time_features_test = copy.deepcopy(df_time_features_range)
        df_time_features_train = df_time_features_train[df_time_features_train['test_train']=='train'] # picking the train sets
        df_time_features_train.reset_index(drop=True,inplace=True)
        df_time_features_test = df_time_features_test[df_time_features_test['test_train']=='test'] # picking the test sets
        df_time_features_test.reset_index(drop=True,inplace=True)
        label_codes = {'bending1':1,'bending2':1,'cycling':2,'lying':3,'sitting':4,'standing':5,'walking':6}
        df_time_features_train['label_class'] = df_time_features_train.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        df_time_features_test['label_class'] = df_time_features_test.apply(lambda x: label_codes[x['label_class']] if x.label_class else x.label_class,axis=1)
        # taking only the considered features : mean, median, std
        features_range = []
        
        for i in df_time_features_range.iloc[:,0:len(df_time_features_range.columns)-2]: # excluding not required columns
                features_range.append(i)
        features_range = features_range + ['label_class']

        
        x = df_time_features_train[features_range[:len(features_range)-1]]
        y = df_time_features_train['label_class']
        x_test = df_time_features_test[features_range[:len(features_range)-1]]
        y_test = df_time_features_test['label_class']
        

        cv_sk = SKFold(5,shuffle=True,random_state=42)

    
        model_l1 = LogisticRegressionCV(penalty='l1',solver='saga',max_iter=10000,multi_class='multinomial',cv=cv_sk).fit(x,y)
        y_pred = model_l1.predict(x_test)
   
    
        print('l = ' + str(l) + ', ' + 'Accuracy_Score is ' + str(round(accuracy_score(y_test,y_pred),4)) + ', Test Error is ' + str(round(1-accuracy_score(y_test,y_pred),4)))

        return model_l1, x,y,x_test, y_test

for i in range(1,21):
    l1_multi(i)
