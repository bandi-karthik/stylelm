
def G_bayes(i):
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

        cv_kf = SKFold(5,shuffle=True,random_state=42) 
    
        model_gnb = GNB()
        cv_score = cross_val_score(estimator=model_gnb,X=x,y=y,cv=cv_kf,scoring='accuracy')
        cv_score = cv_score.mean()
    
        print('l = ' + str(l) + ', ' + 'Score is ' + str(round(cv_score,4)) + ', Test Error is ' + str(round(1-cv_score,4)))

        return model_gnb, x,y,x_test, y_test

for i in range(1,21):
    G_bayes(i)
