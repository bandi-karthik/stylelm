# using the above interaction df 

num_rows = int(len(df_inter2))

# selecting any 70 percent sample data

data_70 = int(num_rows*0.7)

# getting random indexes of the total rows

random_rows = np.random.choice(num_rows, data_70, replace=False)

# 70 percent of train data
df_train = df_inter2.iloc[random_rows]

df_test = df_inter2.loc[~df_inter2.index.isin(random_rows)]

df_train.reset_index(inplace=True)
df_test.reset_index(inplace=True)
df_train= df_train.drop('index',axis=1)
df_test= df_test.drop('index',axis=1)

print(df_inter2.shape)
print(df_train.shape)
print(df_test.shape)

in_variables = df_train[['AT','V','AP','RH']] # selecting only indepednet variables (no interactions and quads)
dep_variables = df_train['PE']

in_variables = LR.add_constant(in_variables)
model_full = LR.OLS(dep_variables,in_variables).fit()

print(model_full.summary())
print()

# testing the model using train data

df_train = LR.add_constant(df_train)


pe_pred_train = model_full.predict(df_train.iloc[:,:5])

MSE_full_train = mse(df_train.PE,pe_pred_train)

print('Full model MSE using train data (70%) =', MSE_full_train)

# Testing the model using test data

df_test = LR.add_constant(df_test)

pe_pred_test = model_full.predict(df_test.iloc[:,:5])

MSE_full_test = mse(df_test.PE,pe_pred_test)

print('Full model MSE using test data (30%) =', MSE_full_test)

df_train.columns

# Training the model.

in_variables = df_train.loc[:,df_train.columns != 'PE']
dep_variables = df_train.PE

in_variables = LR.add_constant(in_variables)
model_degree2 = LR.OLS(dep_variables, in_variables).fit()

print(model_degree2.summary())

df_sig_train = copy.deepcopy(df_train)
df_sig_test = copy.deepcopy(df_test)

p_values =[]
for i in model_degree2.pvalues:
    p_values.append(float('%.3f'%i))

#geting the variables 
variables = list(model_degree2.params.index) # const is also taken

# storing significant_terms , where p is < 0.05
significant_terms = []

in_significant = []


for i in range(len(p_values)):
    if p_values[i]<0.05:
       significant_terms.append(variables[i]) 
    else:
        in_significant.append(variables[i])

in_significant

in_var = df_sig_train[significant_terms]
dep_var = df_sig_train.PE

in_var = LR.add_constant(in_var)
model_removed = LR.OLS(dep_var,in_var).fit()

print(model_removed.summary())

# testing the model using train data

sig_pe_pred_train = model_removed.predict(df_sig_train[significant_terms])

MSE_sig_train = mse(df_sig_train.PE,sig_pe_pred_train)

print('inter_quad model (after removing insignificant variable) MSE using train data (70%) =', MSE_sig_train)

# Testing the model using test data
sig_pe_pred_test = model_removed.predict(df_sig_test[significant_terms])

MSE_sig_test = mse(df_sig_test.PE,sig_pe_pred_test)

print('inter_quad model (after removing insignificant variable) MSE using test data (30%) =', MSE_sig_test)

MSE_summary = pd.DataFrame ({'Model type':['Plain features','with interaction & quadratic'],
                             'Train MSE' : [MSE_full_train,MSE_sig_train],
                             'Test MSE' : [MSE_full_test,MSE_sig_test]})

MSE_summary
