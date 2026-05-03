# scaling the data as PCA depedents on data variability 

component_score ={}

ss = StandardScaler()

x_train_s = ss.fit_transform(x)
x_test_s = ss.transform(x_test)

m_vector = list(range(1,len(x.columns)+1)) # as we know that number of features = number of components, traversing till the count of features

for i in m_vector :
    principle = PCA(n_components=i)
    pca_x = principle.fit_transform(x_train_s)

    LR_model = LR()
    cross_pca = cross_validate(LR_model,pca_x,y,cv=5,scoring='neg_mean_squared_error')
    component_score[i] = [abs(np.mean(cross_pca['test_score']))]

components_df = pd.DataFrame(component_score).T

components_df.reset_index(inplace=True)
components_df.columns = ['components','component_error']
components_df = components_df.sort_values(by='component_error',ascending=True)
components_df

print('The least error is =', list(components_df.iloc[0])[1])
print('The Best component =', list(components_df.iloc[0])[0])
Best_M = int(list(components_df.iloc[0])[0]) # picking the least error

# fitting the PCR using the best M (obtained on tuning using cv) on full data
model_pca = PCA(n_components = Best_M)
lr_model = LR()
x_train_scaled_pca = model_pca.fit_transform(x)
x_test_scaled_pca = model_pca.transform(x_test)

y_pred_pcr = lr_model.fit(x_train_scaled_pca,y).predict(x_test_scaled_pca)

print('Test Error using PCR =', mse(y_test,y_pred_pcr))

xgb_alpha = {}
alpha_set = [i for i in np.logspace(-2,2,100)] # using log values starting from 10 power -2 to 10 power 2
for i in alpha_set:
    xgb_model = XGBR(alpha=i,random_state=42)
    cross_xgb = cross_validate(xgb_model,x,y,cv=5,scoring='neg_mean_squared_error')
    xgb_alpha[i] = [abs(cross_xgb['test_score'].mean())]
    
xgb_df = pd.DataFrame(xgb_alpha).T

xgb_df.reset_index(inplace=True)
xgb_df.columns = ['L1 Penalty','error']
xgb_df = xgb_df.sort_values(by='error',ascending=True)
xgb_df

print('The least error is =', list(xgb_df.iloc[0])[1])
print('The Best alpha (L1 penalty) =', list(xgb_df.iloc[0])[0])
Best_alpha = int(list(xgb_df.iloc[0])[0]) # picking the least error

# using the best alpha to build the tree on full data
xgboost_tree = XGBR(alpha=Best_alpha).fit(x,y)

y_boost_pred = xgboost_tree.predict(x_test)
print('The test Error for XGB is =', mse(y_test,y_boost_pred))
