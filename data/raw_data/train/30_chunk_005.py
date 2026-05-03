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
