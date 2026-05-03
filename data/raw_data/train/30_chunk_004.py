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
