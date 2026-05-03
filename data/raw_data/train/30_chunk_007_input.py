model_deg3_AP, in_variables_df_AP = fit_polynomial_regression('AP')
plot_residuals(model_deg3_AP, in_variables_df_AP, 'Residual plot of AP')

model_deg3_RH, in_variables_df_RH = fit_polynomial_regression('RH')
plot_residuals(model_deg3_RH, in_variables_df_RH, 'Residual of RH')
