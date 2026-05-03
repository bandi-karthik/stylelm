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
