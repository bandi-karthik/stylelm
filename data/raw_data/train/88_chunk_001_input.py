import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
import itertools
import copy
from sklearn.preprocessing import PolynomialFeatures, MinMaxScaler
from sklearn.metrics import mean_squared_error as mse
from sklearn.neighbors import KNeighborsRegressor

# Load dataset
df = pd.read_excel('../data/CCPP/Folds5x2_pp.xlsx', sheet_name=0)
print(df.isna().sum())
print(df.shape)

# Exploratory analysis
sns.pairplot(df, kind='scatter')
plt.show()
sns.pairplot(df, x_vars=df.columns[:4], y_vars='PE', kind='scatter', hue='PE')
sns.pairplot(df, hue='PE')

# Descriptive statistics with IQR and range
df_desc = pd.DataFrame(df.describe()).drop(index=['std', 'count'])
df_desc.rename(index={'50%': 'median', '25%': 'first_quartile', '75%': 'third_quartile'}, inplace=True)

q1_loc = df_desc.index.get_loc('first_quartile')
q3_loc = df_desc.index.get_loc('third_quartile')
df_desc.loc['IQR'] = df_desc.iloc[q3_loc] - df_desc.iloc[q1_loc]
df_desc.loc['range'] = df_desc.iloc[df_desc.index.get_loc('max')] - df_desc.iloc[df_desc.index.get_loc('min')]
print(df_desc)

# Simple linear regression for each predictor with confidence interval plot
coefficients_simple = {}

def fit_simple_lr(feature, target, df, coef_store):
    x = sm.add_constant(df[feature])
    model = sm.OLS(target, x).fit()
    print(model.summary())
    b1 = model.params.iloc[1]
    ci_lo, ci_hi = model.conf_int().iloc[1]
    coef_store[feature] = b1
    std_err = model.bse.iloc[1]
    x_range = np.linspace(b1 - 2 * std_err, b1 + 2 * std_err, 10)
    plt.fill_between(x_range, ci_lo, ci_hi, alpha=0.2, color='b', label='Confidence Interval')
    plt.scatter(b1, b1, color='green', label='B1 coeff')
    plt.ylim(ci_lo - 0.02, ci_hi + 0.02)
    plt.title(f'{feature} confidence interval')
    plt.xlabel('Estimated Coef B1')
    plt.ylabel('Confidence interval range')
    plt.legend(loc='upper right')
    plt.show()
    print('Estimated coef B1 =', b1)
    print('Standard error of the coeff =', std_err)
    plt.figure(figsize=(6, 5))
    sns.boxplot(y=df[feature])
    plt.title(f'{feature} boxplot to check outliers')
    plt.show()
    return b1

target = df['PE']
for feature in ['AT', 'V', 'AP', 'RH']:
    fit_simple_lr(feature, target, df, coefficients_simple)

# Outlier detection for AP and RH
for feat in ['AP', 'RH']:
    upper = df_desc[feat].loc['third_quartile'] + 1.5 * df_desc[feat].loc['IQR']
    lower = df_desc[feat].loc['first_quartile'] - 1.5 * df_desc[feat].loc['IQR']
    print(f'Limit for upper whisker ({feat}) is', upper)
    print(f'Limit for lower whisker ({feat}) is', lower)
    print(df[(df[feat] > upper) | (df[feat] < lower)])

# Multiple linear regression with all features
coefficients_multiple = {}
x_all = sm.add_constant(df.iloc[:, :4])
model_all = sm.OLS(df.iloc[:, 4:], x_all).fit()
print(model_all.summary())
for i, feat in enumerate(['AT', 'V', 'AP', 'RH'], 1):
    coefficients_multiple[feat] = model_all.params.iloc[i]

# Correlation and VIF analysis
print(df.corr())
features = [c for c in df.columns if c != 'PE']
r2_values, vif_values = [], []
for feat in features:
    y_ind = df[feat]
    x_ind = sm.add_constant(df[[c for c in features if c != feat]])
    r2 = sm.OLS(y_ind, x_ind).fit().rsquared
    r2_values.append(float(r2))
    vif_values.append(float(1 / (1 - r2)))
print('columns', features)
print('r2_values', r2_values)
print('vif_values', vif_values)

# Coefficient comparison plot
plt.figure(figsize=(8, 4))
sns.scatterplot(x=list(coefficients_simple.values()), y=list(coefficients_multiple.values()),
                hue=list(coefficients_simple.keys()))
plt.xlabel('Simple Linear Reg Coefficients')
plt.ylabel('Multiple Reg Coefficients')
plt.legend(loc='lower right')
plt.show()

# Polynomial regression (degree 3) for each feature with residual plots
def fit_poly_lr(feature, df, degree=3):
    x = df[[feature]]
    poly = PolynomialFeatures(degree)
    x_poly = poly.fit_transform(x)
    col_names = ['const'] + [f'{feature}^{i}' for i in range(1, degree + 1)]
    x_df = pd.DataFrame(x_poly, columns=col_names)
    model = sm.OLS(df['PE'], x_df).fit()
    print(model.summary())
    y_pred = model.predict(x_df)
    residuals = df['PE'] - y_pred
    sns.scatterplot(x=y_pred, y=residuals, c='g')
    plt.xlabel('Fitted or predicted values')
    plt.ylabel('Residuals')
    plt.title(f'Residual plot of {feature}')
    plt.show()
    return x_df

for feat in ['AT', 'V', 'AP', 'RH']:
    fit_poly_lr(feat, df)

# Interaction terms
df_inter = copy.deepcopy(df)
ind_features = [c for c in df_inter.columns if c != 'PE']
interactions = [list(combo) for combo in itertools.combinations(ind_features, 2)]

for combo in interactions:
    col = '_'.join(combo) + '_interaction'
    df_inter[col] = df_inter[combo[0]]
    for feat in combo[1:]:
        df_inter[col] = df_inter[col] * df_inter[feat]

# Add quadratic terms
df_inter2 = copy.deepcopy(df_inter)
for feat in ind_features:
    df_inter2[f'{feat}^2'] = df[feat] ** 2

# Train/test split (70/30 random sample)
n_rows = len(df_inter2)
train_idx = np.random.choice(n_rows, int(n_rows * 0.7), replace=False)
df_train = df_inter2.iloc[train_idx].reset_index(drop=True)
df_test = df_inter2[~df_inter2.index.isin(train_idx)].reset_index(drop=True)
df_train = sm.add_constant(df_train)
df_test = sm.add_constant(df_test)
print(df_inter2.shape, df_train.shape, df_test.shape)

# Full model (plain features only)
x_train_plain = df_train.iloc[:, :5]
model_plain = sm.OLS(df_train['PE'], x_train_plain).fit()
print(model_plain.summary())
mse_plain_train = mse(df_train['PE'], model_plain.predict(x_train_plain))
mse_plain_test = mse(df_test['PE'], model_plain.predict(df_test.iloc[:, :5]))
print('Full model MSE train (70%):', mse_plain_train)
print('Full model MSE test (30%):', mse_plain_test)

# Full degree-2 interaction model
x_train_full = df_train.loc[:, df_train.columns != 'PE']
model_deg2 = sm.OLS(df_train['PE'], sm.add_constant(x_train_full)).fit()
print(model_deg2.summary())

p_values = [float(f'{p:.3f}') for p in model_deg2.pvalues]
variables = list(model_deg2.params.index)
significant = [variables[i] for i, p in enumerate(p_values) if p < 0.05]
insignificant = [variables[i] for i, p in enumerate(p_values) if p >= 0.05]
print(insignificant)

model_sig = sm.OLS(df_train['PE'], sm.add_constant(df_train[significant])).fit()
print(model_sig.summary())
mse_sig_train = mse(df_train['PE'], model_sig.predict(df_train[significant]))
mse_sig_test = mse(df_test['PE'], model_sig.predict(df_test[significant]))
print('Interaction+quad model MSE train:', mse_sig_train)
print('Interaction+quad model MSE test:', mse_sig_test)

mse_summary = pd.DataFrame({
    'Model type': ['Plain features', 'with interaction & quadratic'],
    'Train MSE': [mse_plain_train, mse_sig_train],
    'Test MSE': [mse_plain_test, mse_sig_test]
})
print(mse_summary)

# KNN regression without and with scaling
x_tr = df_train.iloc[:, 1:5]
y_tr = df_train.iloc[:, 5:6]
x_te = df_test.iloc[:, 1:5]
y_te = df_test.iloc[:, 5:6]

k_inv, test_errs_knn, train_errs_knn = [], [], []
for k in range(1, 101):
    m = KNeighborsRegressor(n_neighbors=k)
    m.fit(x_tr, y_tr)
    test_errs_knn.append(mse(y_te, m.predict(x_te)))
    train_errs_knn.append(mse(y_tr, m.predict(x_tr)))
    k_inv.append(1 / k)

print('Min test error: No Scaling =', min(test_errs_knn))
plt.plot(k_inv, test_errs_knn, label='Test MSE', c='r')
plt.plot(k_inv, train_errs_knn, label='Train MSE', c='g')
plt.xlabel('Inverted K: 1/K')
plt.ylabel('MSE')
plt.title('No Scaling KNN plot')
plt.legend()
plt.show()

scaler = MinMaxScaler()
x_tr_scaled = scaler.fit_transform(x_tr)
x_te_scaled = scaler.transform(x_te)

test_errs_scaled, train_errs_scaled = [], []
for k in range(1, 101):
    m = KNeighborsRegressor(n_neighbors=k)
    m.fit(x_tr_scaled, y_tr)
    test_errs_scaled.append(mse(y_te, m.predict(x_te_scaled)))
    train_errs_scaled.append(mse(y_tr, m.predict(x_tr_scaled)))

print('Min test error: with Scaling =', min(test_errs_scaled))
plt.plot(k_inv, test_errs_scaled, label='Test MSE', c='r')
plt.plot(k_inv, train_errs_scaled, label='Train MSE', c='g')
plt.xlabel('Inverted K: 1/K')
plt.ylabel('MSE')
plt.title('Scaled KNN plot')
plt.legend()
plt.show()

summary = pd.DataFrame({
    'Linear / Linear Refined': [mse_plain_test, mse_sig_test],
    'KNN No Scale / Scaled': [min(test_errs_knn), min(test_errs_scaled)]
})
print('Test Errors of Linear model and KNN')
print(summary)
