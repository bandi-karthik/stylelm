def fit_multiple_linear_regression(dataframe):
    independent = LR.add_constant(dataframe.iloc[:, :4])
    dependent = dataframe.iloc[:, 4:]
    return LR.OLS(dependent, independent).fit()


def calculate_vif_values(dataframe, target_column='PE'):
    feature_columns = list(dataframe.columns)
    feature_columns.remove(target_column)
    r2_values = []
    vif_values = []

    for feature_name in feature_columns:
        y_independent = dataframe[feature_name]
        other_features = [column for column in feature_columns if column != feature_name]
        x_independent = LR.add_constant(dataframe[other_features])
        model = LR.OLS(y_independent, x_independent).fit()
        r2 = model.rsquared
        r2_values.append(float(r2))
        vif_values.append(float(1 / (1 - r2)))

    print('columns', feature_columns)
    print('r2_values', r2_values)
    print('vif_values', vif_values)
    return feature_columns, r2_values, vif_values


coefficents_multiple_reg = {}
model_all = fit_multiple_linear_regression(df)
for feature_name, coefficient in zip(['AT', 'V', 'AP', 'RH'], model_all.params.iloc[1:5]):
    coefficents_multiple_reg[feature_name] = coefficient
print(model_all.summary())
print(df.corr())
calculate_vif_values(df)

print('Simple Linear regression coefficents')
for feature, coefficient in coefficents_reg.items():
    print(f'{feature} = {coefficient}')
print('Multiple regression coefficents')
for feature, coefficient in coefficents_multiple_reg.items():
    print(f'{feature} = {coefficient}')
sns.scatterplot(x=coefficents_reg.values(), y=coefficents_multiple_reg.values(), hue=coefficents_reg.keys())
plt.xlabel('Simple Linear Reg Coefficents')
plt.ylabel('Multiple Reg Coefficents')
plt.legend(loc='lower right')
plt.show()
