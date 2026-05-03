import numpy as np
import pandas as pd
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import RFECV
from sklearn.linear_model import LogisticRegression, LogisticRegressionCV
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, confusion_matrix, roc_curve, roc_auc_score
from imblearn.over_sampling import SMOTE
from sklearn.naive_bayes import GaussianNB, MultinomialNB

DATASETS = ['bending1', 'bending2', 'cycling', 'lying', 'sitting', 'standing', 'walking']
DATA_ROOT = '../data/AReM'
STAT_COLS = ['min', 'max', 'mean', 'median', 'std', '1stquartile', '3rdquartile']
RENAME_MAP = {'50%': 'median', '25%': '1stquartile', '75%': '3rdquartile'}
LABEL_CODES = {'bending1': 1, 'bending2': 1, 'cycling': 2, 'lying': 3,
               'sitting': 4, 'standing': 5, 'walking': 6}
BINARY_LABELS = {'bending1', 'bending2'}

# (Assumes bending2_dataset4 and helper functions from notebook 89 are available)

time_series_cols = []

def split_data(split_count):
    global time_series_cols
    time_series_cols = []

    col_dict = {f'{stat}_{seg}': [np.nan]
                for stat in STAT_COLS
                for seg in range(1, 6 * split_count + 1)}
    col_dict['label_class'] = np.nan
    col_dict['test_train'] = np.nan
    df_features = pd.DataFrame(col_dict).dropna()

    for dataset in DATASETS:
        n_files = 7 if dataset == 'bending1' else 6 if dataset == 'bending2' else 15
        for file_idx in range(1, n_files + 1):
            if dataset == 'bending2' and file_idx == 4:
                df_file = bending2_dataset4
            else:
                df_file = pd.read_csv(f'{DATA_ROOT}/{dataset}/dataset{file_idx}.csv',
                                      skiprows=3, header=1, usecols=list(range(7)))
            row = []
            for segment in np.array_split(df_file, split_count):
                desc = pd.DataFrame(segment).describe().rename(index=RENAME_MAP)
                for stat in STAT_COLS:
                    for i in range(6):
                        row.append(float(desc.iloc[:, 1:].loc[stat].iloc[i]))
            row.append(dataset)
            is_test = file_idx in ([1, 2] if dataset in ('bending1', 'bending2') else [1, 2, 3])
            row.append('test' if is_test else 'train')
            df_features.loc[len(df_features)] = row

    for i in range(split_count):
        time_series_cols += [(6 * i) + x for x in [1, 2, 6]]

    return df_features

df_time_features = split_data(1)
df_time_features.insert(0, 'Instance', df_time_features.index + 1)

# Binary classification: bending vs rest
df_binary = copy.deepcopy(df_time_features)
df_binary['label_class'] = df_binary.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)

feature_cols = [c for c in df_binary.columns if c not in ('Instance', 'label_class', 'test_train')]

# Filter features: mean, median, std matching time_series_cols
TIME_STATS = ['mean', 'median', 'std']
features_3 = [f for f in feature_cols
              if int(f[f.index('_') + 1:]) in time_series_cols and f[:f.index('_')] in TIME_STATS]
print(features_3)

df_binary_train = df_binary[df_binary['test_train'] == 'train'].reset_index(drop=True)
sns.pairplot(df_binary_train[features_3 + ['label_class']],
             x_vars=features_3, y_vars=features_3,
             hue='label_class', palette={1: 'green', 0: 'pink'})
plt.show()

# Split with 2 time segments
df_split2 = split_data(2)
df_binary_2 = copy.deepcopy(df_split2)
df_binary_2['label_class'] = df_binary_2.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
feat_cols_2 = [f for f in df_binary_2.columns
               if f not in ('label_class', 'test_train') and '_' in f
               and int(f[f.index('_') + 1:]) in time_series_cols
               and f[:f.index('_')] in TIME_STATS]
print(feat_cols_2)
df_bin_train2 = df_binary_2[df_binary_2['test_train'] == 'train'].reset_index(drop=True)

def run_rfecv_binary(split_count, use_smote=False):
    df_split = split_data(split_count)
    df_split = df_split[df_split['test_train'] == 'train'].reset_index(drop=True)
    df_split['label_class'] = df_split.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
    feat_cols = [c for c in df_split.columns if c not in ('label_class', 'test_train')]
    x = df_split[feat_cols]
    y = df_split['label_class']
    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(x)
    if use_smote:
        x_scaled, y = SMOTE(random_state=len(df_split)).fit_resample(x_scaled, y)
    cv = StratifiedKFold(5, shuffle=True, random_state=42 if use_smote else 69)
    model = LogisticRegression(max_iter=1000, solver='lbfgs', C=1e10)
    selector = RFECV(estimator=model, step=1, cv=cv, scoring='accuracy')
    selector.fit(x_scaled, y)
    n_params = len(x.columns[selector.support_])
    cv_acc = float(round(np.max(selector.cv_results_['mean_test_score']), 4))
    print(f'l = {split_count}, parameters = {n_params}, CV_accuracy_score = {cv_acc}')
    return model, x_scaled, y, list(x.columns[selector.support_]), scaler

for i in range(1, 21):
    run_rfecv_binary(i)

# Best split for binary classification
best_split = 20
model_bin, x_train_bin, y_train_bin, selected_features, scaler_bin = run_rfecv_binary(best_split)
print(selected_features)

df_train_bin = split_data(best_split)
df_train_bin = df_train_bin[df_train_bin['test_train'] == 'train'].reset_index(drop=True)
df_train_bin['label_class'] = df_train_bin.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
x_tr = df_train_bin[selected_features]
y_tr = df_train_bin['label_class']
fitted = model_bin.fit(x_tr, y_tr)
y_pred = fitted.predict(x_tr)
print('Accuracy_score =', accuracy_score(y_tr, y_pred))

def plot_roc(y_true, y_prob, title):
    fpr, tpr, _ = roc_curve(y_true, y_prob)
    auc = roc_auc_score(y_true, y_prob)
    print(f'ROC_AUC Score = {auc}')
    plt.figure(figsize=(6, 4))
    plt.plot(fpr, tpr)
    plt.plot([0, 1], [0, 1], linestyle='dotted', label='optimal classifier')
    plt.scatter([1], [1], c='r', label='TH = 0')
    plt.scatter([0], [0], c='g', label='TH = 1')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title(title)
    plt.legend()
    plt.show()

y_prob_tr = fitted.predict_proba(x_tr)[:, 1]
plot_roc(y_tr, y_prob_tr, 'Train ROC')

# Statsmodels logit for p-values
x_sm = sm.add_constant(StandardScaler().fit_transform(x_tr))
model_sm = sm.Logit(y_tr, x_sm).fit(maxiter=1000, method='lbfgs')
print(model_sm.summary())

# Test evaluation
df_test_bin = split_data(best_split)
df_test_bin = df_test_bin[df_test_bin['test_train'] == 'test'].reset_index(drop=True)
df_test_bin['label_class'] = df_test_bin.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
x_te = scaler_bin.fit_transform(df_test_bin[selected_features])
y_te = df_test_bin['label_class']
model_te = model_bin.fit(x_te, y_te)
y_te_pred = model_te.predict(x_te)
print('Accuracy_score =', accuracy_score(y_te, y_te_pred))

# SMOTE oversampling
for i in range(1, 21):
    run_rfecv_binary(i, use_smote=True)

split_smote = 12
model_sm_fit, feat_sm, x_sm_tr, y_sm_tr, scaler_sm = run_rfecv_binary(split_smote, use_smote=True)
model_sm_fitted = model_sm_fit.fit(x_sm_tr, y_sm_tr)
print('Accuracy Score Train Sampled =', accuracy_score(y_sm_tr, model_sm_fitted.predict(x_sm_tr)))
plot_roc(y_sm_tr, model_sm_fitted.predict_proba(x_sm_tr)[:, 1], 'Train ROC (SMOTE)')

df_test_sm = split_data(split_smote)
df_test_sm = df_test_sm[df_test_sm['test_train'] == 'test'].reset_index(drop=True)
df_test_sm['label_class'] = df_test_sm.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
x_te_sm = scaler_sm.fit_transform(df_test_sm[feat_sm])
y_te_sm = df_test_sm['label_class']
model_sm_te = model_sm_fit.fit(x_te_sm, y_te_sm)
print('Accuracy Score Test Sampling =', accuracy_score(y_te_sm, model_sm_te.predict(x_te_sm)))
plot_roc(y_te_sm, model_sm_te.predict_proba(x_te_sm)[:, 1], 'Test ROC (SMOTE)')

# L1 binary sweep
for l in range(1, 21):
    df_r = split_data(l)
    df_r = df_r[df_r['test_train'] == 'train'].reset_index(drop=True)
    df_r['label_class'] = df_r.apply(lambda r: 1 if r.label_class in BINARY_LABELS else 0, axis=1)
    feat = [c for c in df_r.columns if c not in ('label_class', 'test_train')]
    x = StandardScaler().fit_transform(df_r[feat])
    y = df_r['label_class']
    m = LogisticRegressionCV(penalty='l1', solver='liblinear', max_iter=1000, cv=5,
                              scoring='accuracy', random_state=42).fit(x, y)
    print(f'l = {l}, Accuracy_Score is {accuracy_score(y, m.predict(x))}')

def run_l1_multinomial(split_count):
    df_split = split_data(split_count)
    df_tr = df_split[df_split['test_train'] == 'train'].reset_index(drop=True)
    df_te = df_split[df_split['test_train'] == 'test'].reset_index(drop=True)
    for d in [df_tr, df_te]:
        d['label_class'] = d.apply(lambda r: LABEL_CODES.get(r.label_class, r.label_class), axis=1)
    feat = [c for c in df_split.columns if c not in ('label_class', 'test_train')]
    x_tr = df_tr[feat]
    y_tr = df_tr['label_class']
    x_te = df_te[feat]
    y_te = df_te['label_class']
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    model = LogisticRegressionCV(penalty='l1', solver='saga', max_iter=10000,
                                  multi_class='multinomial', cv=cv).fit(x_tr, y_tr)
    y_pred = model.predict(x_te)
    acc = round(accuracy_score(y_te, y_pred), 4)
    print(f'l = {split_count}, Accuracy_Score is {acc}, Test Error is {round(1 - acc, 4)}')
    return model, x_tr, y_tr, x_te, y_te

for i in range(1, 21):
    run_l1_multinomial(i)

def plot_multiclass_roc(y_true, y_pred, y_prob, title):
    labels = {1: 'bending', 2: 'cycling', 3: 'lying', 4: 'sitting', 5: 'standing', 6: 'walking'}
    cm_val = confusion_matrix(y_true, y_pred)
    print('confusion Matrix is\n', cm_val)
    plt.figure(figsize=(10, 6))
    for i in range(1, 7):
        fpr, tpr, _ = roc_curve(y_pred == i, y_prob[:, i - 1])
        auc = roc_auc_score(y_pred == i, y_prob[:, i - 1])
        plt.plot(fpr, tpr, label=f'{labels[i]} AUC {round(auc, 4)}')
    plt.plot([0, 1], [0, 1], linestyle='dotted')
    plt.title(title)
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.legend(loc='lower right')
    plt.show()

model_l1, x_tr_l1, y_tr_l1, x_te_l1, y_te_l1 = run_l1_multinomial(5)
m_full = model_l1.fit(x_tr_l1, y_tr_l1)
plot_multiclass_roc(y_tr_l1, m_full.predict(x_tr_l1), m_full.predict_proba(x_tr_l1), 'L1 Pen Multinomial Train ROC')
plot_multiclass_roc(y_te_l1, m_full.predict(x_te_l1), m_full.predict_proba(x_te_l1), 'L1 Pen Multinomial Test ROC')

def run_gaussian_nb(split_count):
    df_split = split_data(split_count)
    df_tr = df_split[df_split['test_train'] == 'train'].reset_index(drop=True)
    df_te = df_split[df_split['test_train'] == 'test'].reset_index(drop=True)
    for d in [df_tr, df_te]:
        d['label_class'] = d.apply(lambda r: LABEL_CODES.get(r.label_class, r.label_class), axis=1)
    feat = [c for c in df_split.columns if c not in ('label_class', 'test_train')]
    x_tr = df_tr[feat]
    y_tr = df_tr['label_class']
    x_te = df_te[feat]
    y_te = df_te['label_class']
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    model = GaussianNB()
    score = cross_val_score(model, x_tr, y_tr, cv=cv, scoring='accuracy').mean()
    print(f'l = {split_count}, Score is {round(score, 4)}, Test Error is {round(1 - score, 4)}')
    return model, x_tr, y_tr, x_te, y_te

for i in range(1, 21):
    run_gaussian_nb(i)

model_gnb, x_tr_g, y_tr_g, x_te_g, y_te_g = run_gaussian_nb(1)
fitted_gnb = model_gnb.fit(x_tr_g, y_tr_g)
plot_multiclass_roc(y_tr_g, fitted_gnb.predict(x_tr_g), fitted_gnb.predict_proba(x_tr_g), 'Gaussian NB Train ROC')
plot_multiclass_roc(y_te_g, fitted_gnb.predict(x_te_g), fitted_gnb.predict_proba(x_te_g), 'Gaussian NB Test ROC')

def run_multinomial_nb(split_count):
    df_split = split_data(split_count)
    df_tr = df_split[df_split['test_train'] == 'train'].reset_index(drop=True)
    df_te = df_split[df_split['test_train'] == 'test'].reset_index(drop=True)
    for d in [df_tr, df_te]:
        d['label_class'] = d.apply(lambda r: LABEL_CODES.get(r.label_class, r.label_class), axis=1)
    feat = [c for c in df_split.columns if c not in ('label_class', 'test_train')]
    x_tr = df_tr[feat]
    y_tr = df_tr['label_class']
    x_te = df_te[feat]
    y_te = df_te['label_class']
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    model = MultinomialNB()
    score = cross_val_score(model, x_tr, y_tr, cv=cv, scoring='accuracy').mean()
    print(f'l = {split_count}, Score is {round(score, 4)}, Test Error is {round(1 - score, 4)}')
    return model, x_tr, y_tr, x_te, y_te

for i in range(1, 21):
    run_multinomial_nb(i)

model_mnb, x_tr_m, y_tr_m, x_te_m, y_te_m = run_multinomial_nb(14)
fitted_mnb = model_mnb.fit(x_tr_m, y_tr_m)
plot_multiclass_roc(y_tr_m, fitted_mnb.predict(x_tr_m), fitted_mnb.predict_proba(x_tr_m), 'Multinomial NB Train ROC')
plot_multiclass_roc(y_te_m, fitted_mnb.predict(x_te_m), fitted_mnb.predict_proba(x_te_m), 'Multinomial NB Test ROC')
