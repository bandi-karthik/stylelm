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
