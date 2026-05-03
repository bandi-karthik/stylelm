def fit_polynomial_regression(feature_name, degree=3):
    polynomial_features = PolynomialFeatures(degree)
    transformed_values = polynomial_features.fit_transform(df[[feature_name]])
    column_names = ['const'] + [feature_name if power == 1 else f'{feature_name}^{power}' for power in range(1, degree + 1)]
    transformed_dataframe = pd.DataFrame(transformed_values, columns=column_names)
    model = LR.OLS(df.PE, transformed_dataframe).fit()
    print(model.summary())
    print()
    return model, transformed_dataframe


def plot_residuals(model, feature_dataframe, title):
    predicted_values = model.predict(feature_dataframe)
    residuals = df.PE - predicted_values
    sns.scatterplot(x=predicted_values, y=residuals, c='g')
    plt.xlabel('Fitted or predicted values')
    plt.ylabel('Residuals')
    plt.title(title)
    plt.show()
    print()


print(df.columns)
model_deg3_AT, in_variables_df_AT = fit_polynomial_regression('AT')
plot_residuals(model_deg3_AT, in_variables_df_AT, 'Residual plot of AT')
model_deg3_V, in_variables_df_V = fit_polynomial_regression('V')
plot_residuals(model_deg3_V, in_variables_df_V, 'Residual plot of V')
