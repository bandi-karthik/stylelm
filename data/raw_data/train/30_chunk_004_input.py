def outlier_limits(summary, feature_name):
    upper_limit = summary[feature_name].loc['third_quartile'] + 1.5 * summary[feature_name].loc['IQR']
    lower_limit = summary[feature_name].loc['first_quartile'] - 1.5 * summary[feature_name].loc['IQR']
    print('limit for upper whisker is ', upper_limit)
    print('limit for lower whisker is ', lower_limit)
    return lower_limit, upper_limit


def get_outliers(dataframe, feature_name, lower_limit, upper_limit):
    return dataframe[(dataframe[feature_name] > upper_limit) | (dataframe[feature_name] < lower_limit)]


model_AP = run_simple_regression_and_plot('AP', 'ambient_pressure (AP)', coefficents_reg)
ap_lower, ap_upper = outlier_limits(df_desc, 'AP')
get_outliers(df, 'AP', ap_lower, ap_upper)

model_RH = run_simple_regression_and_plot('RH', 'relative_humidity (RH)', coefficents_reg)
rh_lower, rh_upper = outlier_limits(df_desc, 'RH')
rh_outliers = get_outliers(df, 'RH', rh_lower, rh_upper)
rh_outliers
rh_outliers.count()
