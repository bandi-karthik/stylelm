def run_simple_regression_and_plot(feature_name, title, coefficient_store):
    independent = LR.add_constant(df[feature_name])
    dependent = df['PE']
    model = LR.OLS(dependent, independent).fit()
    print(model.summary())
    print()

    coefficient = model.params.iloc[1]
    confidence_low = model.conf_int().iloc[1][0]
    confidence_high = model.conf_int().iloc[1][1]
    standard_error = model.bse.iloc[1]
    coefficient_store[feature_name] = coefficient

    x_range = np.linspace(coefficient - 2 * standard_error, coefficient + 2 * standard_error, 10)
    plt.fill_between(x_range, confidence_low, confidence_high, alpha=0.2, color='b', label='Confidence Interval')
    plt.scatter(coefficient, coefficient, color='green', label='B1 coeff')
    plt.ylim(confidence_low - 0.02, confidence_high + 0.02)
    plt.title(f'{title} confidence interval')
    plt.xlabel('Esitmated Coef B1')
    plt.ylabel('Confidence interval range')
    plt.legend(loc='upper right')
    plt.show()

    print('Estimated coef B1 =', coefficient)
    print('Standard error of the coeff =', standard_error)

    plt.figure(figsize=(6, 5))
    sns.boxplot(y=df[feature_name])
    plt.title(f'{title} boxplot to check outliers')
    plt.show()
    return model


model_AT = run_simple_regression_and_plot('AT', 'ambient_temperature (AT)', coefficents_reg)
model_V = run_simple_regression_and_plot('V', 'vacuum (V)', coefficents_reg)
