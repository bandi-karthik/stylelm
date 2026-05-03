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
