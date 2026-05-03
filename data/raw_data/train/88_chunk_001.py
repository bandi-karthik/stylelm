import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as LR
import itertools
from sklearn.preprocessing import PolynomialFeatures
import copy
from sklearn.metrics import mean_squared_error as mse
from sklearn.neighbors import KNeighborsRegressor as knr
from sklearn.preprocessing import MinMaxScaler

df = pd.read_excel('../data/CCPP/Folds5x2_pp.xlsx',sheet_name=0)

df

df.isna().sum()

df.isnull().sum()

df

df

df.shape

sns.pairplot(df,kind='scatter')
plt.show()

df.head(2)

#taking onnly the independent variables on x axis vs PE on y axis

sns.pairplot(df, x_vars=df.iloc[:,:4],y_vars='PE' ,kind='scatter',hue='PE')

sns.pairplot(df,hue='PE')

# using describe and converting it into dataframe.

df_desc = pd.DataFrame(df.describe())

df_desc

#dropping the std,count values as I dont need it 

df_desc.drop(index=['std','count'],inplace=True)

# renaming 50% to median and 25%, 75%

df_desc.rename(index= {'50%':'median', '25%':'first_quartile','75%':'third_quartile'},inplace=True)

df_desc

# adding interquartile range to the dataframe

location_of_25 = df_desc.index.get_loc('first_quartile')
location_75 = df_desc.index.get_loc('third_quartile')

df_desc.loc['IQR'] = df_desc.iloc[location_75] - df_desc.iloc[location_of_25]

df_desc

# adding range to the dataframe

location_of_max = df_desc.index.get_loc('max')
location_of_min = df_desc.index.get_loc('min')

df_desc.loc['range'] = df_desc.iloc[location_of_max] - df_desc.iloc[location_of_min]

df_desc

df.columns[:]

# PE is the dependent variable and rest are independent variables

#storing coefficents from individual linear regression further use
coefficents_reg = {}

in_variables = df.AT  # independent variables
dep_variables = df['PE'] # dependent variables

# adding B0 coeeficient to make it a full linear equation.
in_variables= LR.add_constant(in_variables)
    
model_LR_AT = LR.OLS(dep_variables,in_variables)
model_AT = model_LR_AT.fit()
print(model_AT.summary())

print()

B1 = model_AT.params.iloc[1]
CI_low = model_AT.conf_int().iloc[1][0]
CI_up = model_AT.conf_int().iloc[1][1]

coefficents_reg['AT'] = B1
STD_AT_coef = model_AT.bse.iloc[1]

x_range = np.linspace(B1-2*STD_AT_coef,B1+2*STD_AT_coef,10)
plt.fill_between(x_range,CI_low,CI_up,alpha=0.2,color='b',label='Confidence Interval')
plt.scatter(B1,B1,color='green',label='B1 coeff')
plt.ylim(CI_low-0.02,CI_up+0.02)
plt.title('ambient_temperature (AT) confidence interval')
plt.xlabel('Esitmated Coef B1')
plt.ylabel('Confidence interval range')
plt.legend(loc='upper right')
plt.show()

print('Estimated coef B1 =', B1)
print('Standard error of the coeff =',STD_AT_coef)

plt.figure(figsize=(6,5))
sns.boxplot(y=df.AT)
plt.title('ambient_temperature (AT) boxplot to check outliers')
plt.show()

in_variables = df.V  # independent variables
dep_variables = df['PE'] # dependent variables

# adding B0 coeeficient to make it a full linear equation.
in_variables= LR.add_constant(in_variables)
    
model_LR_V = LR.OLS(dep_variables,in_variables)
model_V = model_LR_V.fit()
print(model_V.summary())

print()

B1 = model_V.params.iloc[1]
CI_low = model_V.conf_int().iloc[1][0]
CI_up = model_V.conf_int().iloc[1][1]

coefficents_reg['V'] = B1
STD_V_coef = model_V.bse.iloc[1]

x_range = np.linspace(B1-2*STD_V_coef,B1+2*STD_V_coef,10)
plt.fill_between(x_range,CI_low,CI_up,alpha=0.2,color='b',label='Confidence Interval')
plt.scatter(B1,B1,color='green',label='B1 coeff')
plt.ylim(CI_low-0.02,CI_up+0.02)
plt.title('vacuum (V) confidence interval')
plt.xlabel('Esitmated Coef B1')
plt.ylabel('Confidence interval range')
plt.legend(loc='upper right')
plt.show()

print('Estimated coef B1 =', B1)
print('standard error of coef=',STD_V_coef)

plt.figure(figsize=(6,5))
sns.boxplot(y=df.V)
plt.title('vacuum (V) boxplot to check outliers')
plt.show()

in_variables = df.AP  # independent variables
dep_variables = df['PE'] # dependent variables

# adding B0 coeeficient to make it a full linear equation.
in_variables= LR.add_constant(in_variables)
    
model_LR_AP = LR.OLS(dep_variables,in_variables)
model_AP = model_LR_AP.fit()
print(model_AP.summary())

print()

B1 = model_AP.params.iloc[1]
CI_low = model_AP.conf_int().iloc[1][0]
CI_up = model_AP.conf_int().iloc[1][1]

coefficents_reg['AP'] = B1
STD_AP_coef = model_AP.bse.iloc[1]

x_range = np.linspace(B1-2*STD_AP_coef,B1+2*STD_AP_coef,10)
plt.fill_between(x_range,CI_low,CI_up,alpha=0.2,color='b',label='Confidence Interval')
plt.scatter(B1,B1,color='green',label='B1 coeff')
plt.ylim(CI_low-0.02,CI_up+0.02)
plt.title('ambient_pressure (AP) confidence interval')
plt.xlabel('Esitmated Coef B1')
plt.ylabel('Confidence interval range')
plt.legend(loc='upper right')
plt.show()

print('Estimated coef B1 =', B1)
print('standard error of coeff =',STD_AP_coef)

plt.figure(figsize=(6,5))
sns.boxplot(y=df.AP)
plt.title('ambient_pressure (AP) boxplot to check outliers')
plt.show()

df_desc.AP

# finding ranges for the outliers 

outlier_AP_max =  df_desc.AP.loc['third_quartile'] + 1.5 *(df_desc.AP.loc['IQR'])
outlier_AP_min = df_desc.AP.loc['first_quartile'] - 1.5 *(df_desc.AP.loc['IQR'])

print ('limit for upper whisker is ', outlier_AP_max)
print ('limit for lower whisker is ', outlier_AP_min)

# getting all the outliers 

df[(df['AP']>outlier_AP_max) | (df['AP']<outlier_AP_min)]

in_variables = df.RH  # independent variables
dep_variables = df['PE'] # dependent variables

# adding B0 coeeficient to make it a full linear equation.
in_variables= LR.add_constant(in_variables)
    
model_LR_RH = LR.OLS(dep_variables,in_variables)
model_RH = model_LR_RH.fit()
print(model_RH.summary())

print()

B1 = model_RH.params.iloc[1]
CI_low = model_RH.conf_int().iloc[1][0]
CI_up = model_RH.conf_int().iloc[1][1]

coefficents_reg['RH'] = B1
STD_RH_coef = model_RH.bse.iloc[1]

x_range = np.linspace(B1-2*STD_RH_coef,B1+2*STD_RH_coef,10)
plt.fill_between(x_range,CI_low,CI_up,alpha=0.2,color='b',label='Confidence Interval')
plt.scatter(B1,B1,color='green',label='B1 coeff')
plt.ylim(CI_low-0.02,CI_up+0.02)
plt.title('relative_humidity (RH) confidence interval')
plt.xlabel('Esitmated Coef B1')
plt.ylabel('Confidence interval range')
plt.legend(loc='upper right')
plt.show()

print('Estimated coef B1 =', B1)
print('Standard error of the coeff =',STD_RH_coef)

plt.figure(figsize=(6,5))
sns.boxplot(y=df.RH)
plt.title('relative_humidity (RH) boxplot to check outliers')
plt.show()

# finding ranges for the outliers 

outlier_RH_max =  df_desc.RH.loc['third_quartile'] + 1.5 *(df_desc.RH.loc['IQR'])
outlier_RH_min = df_desc.RH.loc['first_quartile'] - 1.5 *(df_desc.RH.loc['IQR'])

print ('limit for upper whisker is ', outlier_RH_max)
print ('limit for lower whisker is ', outlier_RH_min)

# getting all the outliers 

df[(df['RH']>outlier_RH_max) | (df['RH']<outlier_RH_min)]

df[(df['RH']>outlier_RH_max) | (df['RH']<outlier_RH_min)].count()

# storing multilple reg coeeficents for further use.
coefficents_multiple_reg = {}

in_variables = df.iloc[:,:4] # columns data excluding dependent variable PE
dep_variables = df.iloc[:,4:] # only single depednent variable PE

in_variables= LR.add_constant(in_variables)
model_all_var = LR.OLS(dep_variables,in_variables)
model_all = model_all_var.fit()

B1 = model_all.params.iloc[1]
B2 = model_all.params.iloc[2]
B3 = model_all.params.iloc[3]
B4 = model_all.params.iloc[4]


coefficents_multiple_reg['AT'] = B1
coefficents_multiple_reg['V'] = B2
coefficents_multiple_reg['AP'] = B3
coefficents_multiple_reg['RH'] = B4

print(model_all.summary())
print()
print()

df.corr()

r2_values =[]
vif_values =[]
columns = list(df.columns)
columns.remove('PE') # removing the dependent variable.

for i in columns:
    y_independent = df[i]
    x_independent = df[columns[:columns.index(i)] + columns[columns.index(i)+1:]]
    x_independent = LR.add_constant(x_independent)

    model_vif_full = LR.OLS(y_independent, x_independent)
    model_vif = model_vif_full.fit()

    r2 = model_vif.rsquared

    vif = 1/(1-r2)

    r2_values.append(float(r2))
    vif_values.append(float(vif))

print('columns', columns)
print('r2_values', r2_values)
print('vif_values', vif_values)

#simple linear coeff
print('Simple Linear regression coefficents')
print()
for i,j in coefficents_reg.items():
    print(f'{i} = {j}')

#multile linear coeff
print('Multiple regression coefficents')
print()

for i,j in coefficents_multiple_reg.items():
    print(f'{i} = {j}')

plt.figure(figsize=(8,4))
sns.scatterplot(x=coefficents_reg.values(), y= coefficents_multiple_reg.values(),hue=coefficents_reg.keys())
plt.xlabel('Simple Linear Reg Coefficents')
plt.ylabel('Multiple Reg Coefficents')
plt.legend(loc='lower right')
plt.show()

df.columns

in_variables = df[['AT']]
dep_variables=df.PE
function = PolynomialFeatures(3)
fun_deg3 = function.fit_transform(in_variables)

# converting the polynomial values in data frame of AT

in_variables_df_AT = pd.DataFrame(fun_deg3,columns=['const','AT','AT^2','AT^3'])

model_deg3_AT = LR.OLS(dep_variables,in_variables_df_AT).fit()


print(model_deg3_AT.summary())
print()

# predicting y for AT on poly 3
y_AT = model_deg3_AT.predict(in_variables_df_AT)

#residuals of the data

y_AT_res = df.PE - y_AT

# plotting residual vs 
sns.scatterplot(x=y_AT ,y=y_AT_res ,c='g')
plt.xlabel('Fitted or predicted values')
plt.ylabel('Residuals')
plt.title('Residual plot of AT')
plt.show()
print()

in_variables = df[['V']]
dep_variables = df.PE
function = PolynomialFeatures(3)
fun_deg3_v = function.fit_transform(in_variables)

# converting the polynomial values in data frame of AT

in_variables_df_V = pd.DataFrame(fun_deg3_v,columns=['const','V','V^2','V^3'])

model_deg3_V = LR.OLS(dep_variables,in_variables_df_V).fit()

print(model_deg3_V.summary())
print()

# predicting y for AT on poly 3

y_V = model_deg3_V.predict(in_variables_df_V)

#residuals of the data

y_V_res = df.PE - y_V

sns.scatterplot(x=y_V ,y=y_V_res, c='g')
plt.xlabel('Fitted or predicted values')
plt.ylabel('Residuals')
plt.title('Residual plot of V')
plt.show()
print()

in_variables = df[['AP']]
dep_variables = df.PE
function = PolynomialFeatures(3)
fun_deg3 = function.fit_transform(in_variables)

# converting the polynomial values in data frame of AT

in_variables_df_AP = pd.DataFrame(fun_deg3,columns=['const','AP','AP^2','AP^3'])

model_deg3_AP = LR.OLS(dep_variables,in_variables_df_AP).fit()


print(model_deg3_AP.summary())
print()

# predicting y for AT on poly 3
y_AP = model_deg3_AP.predict(in_variables_df_AP)

#residuals of the data

y_AP_res = df.PE - y_AP

sns.scatterplot(x=y_AP ,y=y_AP_res ,c='g')
plt.xlabel('Fitted or predicted values')
plt.ylabel('Residuals')
plt.title('Residual plot of AP')
print()

in_variables = df[['RH']]
dep_variables = df.PE
function = PolynomialFeatures(3)
fun_deg3 = function.fit_transform(in_variables)

# converting the polynomial values in data frame of AT

in_variables_df_RH = pd.DataFrame(fun_deg3,columns=['const','RH','RH^2','RH^3'])

model_deg3_RH = LR.OLS(dep_variables,in_variables_df_RH).fit()

print(model_deg3_RH.summary())
print()

# predicting y for AT on poly 3
y_RH = model_deg3_RH.predict(in_variables_df_RH)

#residuals of the data

y_RH_res = df.PE - y_RH

sns.scatterplot(x=y_RH ,y=y_RH_res ,c='g')

plt.xlabel('Fitted or predicted values')
plt.ylabel('Residuals')
plt.title('Residual of RH')
plt.show()
print()

# new df for interactions

df_inter = copy.deepcopy(df)

df_inter

interaction_columns = [i for i in df_inter.columns]

# removing dependent variable PE 

interaction_columns.remove('PE')
interaction_columns

possible_interaction = []
for i in range(2,3):
    for j in itertools.combinations(interaction_columns,i):
        possible_interaction.append(list(j))

print(possible_interaction)

interaction_variables=[]
interaction_variables_data = []

for i in possible_interaction :
    b=[1]
    c=''
    for j in range(len(i)):
        b=b* df_inter[i[j]]
        c = c + str(i[j]) + '_'
    interaction_variables.append(c+'interaction')
    interaction_variables_data.append(b)

for i in interaction_variables:
    df_inter[i] = interaction_variables_data[interaction_variables.index(i)]

df_inter.head()

# slecting independet and dependent variables
in_variables = df_inter.loc[:,df_inter.columns !='PE']
dep_variables = df_inter.PE

in_variables = LR.add_constant(in_variables)
model_inter = LR.OLS(dep_variables,in_variables)
model_interaction = model_inter.fit()

print(model_interaction.summary())

df_inter2 = copy.deepcopy(df_inter)

degree2_in = ['AT','V','AP','RH']

for i in degree2_in :
    column_name=i+'^2'
    df_inter2[column_name] = df[i]*df[i]

df_inter2.head(2)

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
