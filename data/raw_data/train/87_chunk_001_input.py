import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, classification_report

# Load and preprocess vertebral column dataset
def load_vertebral_data(path):
    col_names = ['pelvic_incidence', 'pelvic_tilt', 'lumbar_lordosis_angle',
                 'sacral_slope', 'pelvic_radius', 'degree_spondylolisthesis', 'class']
    df = pd.read_csv(path, sep=r'\s+', names=col_names)
    df['class'] = df['class'].apply(lambda x: 1 if x == 'AB' else 0)
    return df

df = load_vertebral_data('../data/vertebral_data/column_2C.dat')
print(df.isna().sum())

# Exploratory plots
for col in df.columns[:-1]:
    plt.figure(figsize=(10, 2))
    sns.scatterplot(df, x=col, y='class', hue='class')
    plt.title(f'Scatter Plot of {col} along the class')
    plt.legend(loc='lower right')
    plt.show()

plt.figure(figsize=(10, 6))
sns.pairplot(df, hue='class')
plt.show()

for col in df.columns[:-1]:
    plt.figure(figsize=(5, 3))
    sns.boxplot(df, x='class', y=col, hue='class')
    plt.title(f'Box Plot of {col} along the class')
    plt.legend(loc='upper center')
    plt.show()

# Train/test split: 70% class 0 as train, 140% class 1 as train
df_train = pd.concat([df[df['class'] == 0].iloc[:70], df[df['class'] == 1].iloc[:140]]).reset_index(drop=True)
df_test = pd.concat([df[df['class'] == 0].iloc[70:], df[df['class'] == 1].iloc[140:]]).reset_index(drop=True)

x_train = df_train.iloc[:, :6]
y_train = df_train.iloc[:, 6]
x_test = df_test.iloc[:, :6]
y_test = df_test.iloc[:, 6]

# Sweep k values for Euclidean distance
def sweep_k_values(x_train, y_train, x_test, y_test, metric='euclidean', k_range=range(1, 209)):
    k_vals, train_errs, test_errs = [], [], []
    for k in k_range:
        model = KNeighborsClassifier(n_neighbors=k, metric=metric)
        model.fit(x_train, y_train)
        train_errs.append(1 - accuracy_score(y_train, model.predict(x_train)))
        test_errs.append(1 - accuracy_score(y_test, model.predict(x_test)))
        k_vals.append(k)
    return k_vals, train_errs, test_errs

k_vals_euc, train_err_euc, test_err_euc = sweep_k_values(x_train, y_train, x_test, y_test, 'euclidean')

plt.figure(figsize=(20, 10))
plt.plot(k_vals_euc, train_err_euc, color='orange', label='Train errors')
plt.plot(k_vals_euc, test_err_euc, color='blue', label='Test errors')
plt.xlabel('K Values')
plt.gca().invert_xaxis()
plt.title('Train vs Test errors plot for p=2')
plt.ylabel('Error')
plt.legend()
plt.show()

min_test_euc = min(test_err_euc)
best_k_euc = [k_vals_euc[i] for i, e in enumerate(test_err_euc) if e == min_test_euc]
print('Minimum Test error:', min_test_euc)
print('K values:', best_k_euc)

# Evaluate best k=4 model with full metrics
model_k4 = KNeighborsClassifier(n_neighbors=4, p=2)
model_k4.fit(x_train, y_train)
y_train_pred = model_k4.predict(x_train)
y_test_pred = model_k4.predict(x_test)

print('Train accuracy:', accuracy_score(y_train, y_train_pred))
print('Test accuracy:', accuracy_score(y_test, y_test_pred))

conf = confusion_matrix(y_test, y_test_pred)
sns.heatmap(conf, annot=True, xticklabels=['0', '1'], yticklabels=['0', '1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

tp, fp, fn, tn = conf[1, 1], conf[0, 1], conf[1, 0], conf[0, 0]
print('True Positive Rate:', tp / (tp + fn))
print('True Negative Rate:', tn / (tn + fp))
print('F1 Score:', f1_score(y_test, y_test_pred))
print('Precision:', tp / (tp + fp))
print(classification_report(y_test, y_test_pred))

# Learning curve: vary training set size
best_test_errors, train_sizes = [], []

def run_knn_for_size(df_size_x_train, df_size_y_train, sz):
    errors = []
    for k in range(1, sz, 5):
        m = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
        m.fit(df_size_x_train, df_size_y_train)
        errors.append(1 - accuracy_score(y_test, m.predict(x_test)))
    best_test_errors.append(min(errors))

for sz in range(10, 220, 10):
    n0 = int(sz / 3)
    n1 = sz - n0
    subset = pd.concat([df_train[df_train['class'] == 0].head(n0),
                        df_train[df_train['class'] == 1].head(n1)]).reset_index(drop=True)
    run_knn_for_size(subset.iloc[:, :6], subset.iloc[:, 6], sz)
    train_sizes.append(sz)

plt.plot(train_sizes, best_test_errors, color='black', label='Learning Curve')
plt.xlabel('Size of Training Set')
plt.ylabel('Best Test Error')
plt.title('Learning Curve')
plt.legend()
plt.show()

# Manhattan distance sweep
k_vals_man, train_err_man, test_err_man = [], [], []
best_acc_man = []
for k in range(1, 197, 5):
    m = KNeighborsClassifier(n_neighbors=k, p=1)
    m.fit(x_train, y_train)
    test_err_man.append(1 - accuracy_score(y_test, m.predict(x_test)))
    train_err_man.append(1 - accuracy_score(y_train, m.predict(x_train)))
    best_acc_man.append(accuracy_score(y_test, m.predict(x_test)))
    k_vals_man.append(k)

min_err_man = min(test_err_man)
best_k_man = [k_vals_man[i] for i, e in enumerate(test_err_man) if e == min_err_man]
print('Lowest Test Error using Manhattan:', min_err_man)
print('K values:', best_k_man)

train_errs_for_best_k = []
for k in [6, 11, 26]:
    m = KNeighborsClassifier(n_neighbors=k, p=1)
    m.fit(x_train, y_train)
    train_errs_for_best_k.append(1 - accuracy_score(y_train, m.predict(x_train)))
print('Train errors for k=6,11,26:', train_errs_for_best_k)

plt.plot(best_k_man, [min_err_man] * len(best_k_man), c='g', label='Test Error')
plt.plot(best_k_man, train_errs_for_best_k, c='r', label='Train Error')
plt.xlabel('Increasing K values')
plt.ylabel('Error')
plt.title('Train Vs Test error for K=6,11,26')
plt.legend()
plt.show()

# Minkowski sweep with log-scale p values
best_k = 6
logp_vals = [i / 10 for i in range(1, 11)]
p_values = [float(np.power(10, lp)) for lp in logp_vals]
print('P Values:', p_values)

test_errs_log, train_errs_log = [], []
for p in p_values:
    m = KNeighborsClassifier(n_neighbors=best_k, p=p)
    m.fit(x_train, y_train)
    test_errs_log.append(1 - accuracy_score(y_test, m.predict(x_test)))
    train_errs_log.append(1 - accuracy_score(y_train, m.predict(x_train)))

min_err_log = min(test_errs_log)
best_p_log = [p_values[i] for i, e in enumerate(test_errs_log) if e == min_err_log]
print('Least Test error using multiple p values:', min_err_log)
print('Best P values:', best_p_log)
print('Best P value:', best_p_log[0])
print('Best Log10(p):', math.log10(best_p_log[0]))

# Chebyshev distance sweep (p -> infinity)
k_vals_cheb, test_errs_cheb, train_errs_cheb = [], [], []
for k in range(1, 197, 5):
    m = KNeighborsClassifier(n_neighbors=k, p=math.inf)
    m.fit(x_train, y_train)
    test_errs_cheb.append(1 - accuracy_score(y_test, m.predict(x_test)))
    train_errs_cheb.append(1 - accuracy_score(y_train, m.predict(x_train)))
    k_vals_cheb.append(k)

best_k_cheb = [k_vals_cheb[i] for i, e in enumerate(test_errs_cheb) if e == min(test_errs_cheb)]
print('Best K values for chebyshev:', best_k_cheb)
print('minimum test error chebyshev:', min(test_errs_cheb))
print('The best K value for chebyshev p-> inf is =', best_k_cheb[0])

# Mahalanobis distance sweep
cov_matrix = np.cov(x_train, rowvar=False).T
print(cov_matrix)
cov_inv = np.linalg.pinv(cov_matrix)
print(cov_inv)

k_vals_maha, test_errs_maha, train_errs_maha = [], [], []
for k in range(1, 197, 5):
    m = KNeighborsClassifier(n_neighbors=k, metric='mahalanobis', metric_params={'VI': cov_inv})
    m.fit(x_train, y_train)
    test_errs_maha.append(1 - accuracy_score(y_test, m.predict(x_test)))
    train_errs_maha.append(1 - accuracy_score(y_train, m.predict(x_train)))
    k_vals_maha.append(k)

print('Minimum Test error:', min(test_errs_maha))
best_k_maha = [k_vals_maha[i] for i, e in enumerate(test_errs_maha) if e == min(test_errs_maha)]
print('K values for mahalanobis:', best_k_maha)
print('The best K using mahalanobis is =', 6)

# Summary table
summary = pd.DataFrame({
    'Distane_Metrix': ['Euclidean', 'Manhatan', 'Log', 'Chebyshev', 'Mahalanobis'],
    'Best K value': [best_k_euc[0], best_k_man[0], best_k_man[0], best_k_cheb[0], best_k_maha[1]],
    'Min Test Error': [round(min_test_euc, 2), round(min_err_man, 2), round(min_err_log, 2),
                       round(min(test_errs_cheb), 2), round(min(test_errs_maha), 2)],
    'P(Metric Value)': ['2', '1', round(3.98, 2), 'infy', 'inverse cov matrix'],
    'Least Train Error': [min(train_err_euc), min(train_err_man), min(train_errs_log),
                          min(train_errs_cheb), min(train_errs_maha)]
})
print(summary)

# Weighted KNN with distance weights
for p_val in (1, 2, math.inf):
    k_w, err_w = [], []
    for k in range(1, 197, 5):
        m = KNeighborsClassifier(n_neighbors=k, weights='distance', p=p_val)
        m.fit(x_train, y_train)
        err_w.append(1 - accuracy_score(y_test, m.predict(x_test)))
        k_w.append(k)
    print(f'For P value = {p_val}')
    for i, e in enumerate(err_w):
        if e == min(err_w):
            print(f'k = {k_w[i]} the test error is {e}')

print('The K value for p=inf, chebyshev is =', 16)
print('The least Train error is =', 0)
