import numpy as np
import pandas as pd
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import warnings

DATASETS = ['bending1', 'bending2', 'cycling', 'lying', 'sitting', 'standing', 'walking']
DATA_ROOT = '../data/AReM'
STAT_COLUMNS = ['min', 'max', 'mean', 'median', 'std', '1stquartile', '3rdquartile']
RENAME_MAP = {'50%': 'median', '25%': '1stquartile', '75%': '3rdquartile'}

def get_file_count(dataset):
    return 7 if dataset == 'bending1' else 6 if dataset == 'bending2' else 15

def is_test_file(dataset, file_idx):
    if dataset in ('bending1', 'bending2'):
        return file_idx in (1, 2)
    return file_idx in (1, 2, 3)

def load_dataset_file(dataset, file_idx, bending2_fix):
    if dataset == 'bending2' and file_idx == 4:
        return bending2_fix
    path = f'{DATA_ROOT}/{dataset}/dataset{file_idx}.csv'
    return pd.read_csv(path, skiprows=3, header=1, usecols=list(range(7)))

def fix_bending2_dataset4():
    raw = pd.read_csv(f'{DATA_ROOT}/bending2/dataset4.csv', skiprows=3, header=1)
    df = copy.deepcopy(raw)
    df.dropna(inplace=True)
    for i in range(len(raw)):
        parts = raw['# Columns: time'].loc[i].rstrip().split(' ')
        df.loc[len(df)] = [float(x) for x in parts]
    return df

bending2_dataset4 = fix_bending2_dataset4()

# Build AERM_train and AERM_test by iterating over all datasets/files
sample_df = pd.read_csv(f'{DATA_ROOT}/bending2/dataset4.csv', skiprows=3, header=1)
AERM_test = pd.DataFrame(columns=bending2_dataset4.columns).dropna(axis=1, how='all')
AERM_train = pd.DataFrame(columns=bending2_dataset4.columns).dropna(axis=1, how='all')

print('Individual Test and Train Dataset names')
for dataset in DATASETS:
    n_files = get_file_count(dataset)
    sample = pd.read_csv(f'{DATA_ROOT}/{dataset}/dataset1.csv', skiprows=3, header=1, nrows=1)
    dummy_test = sample.copy()
    dummy_train = sample.copy()

    for file_idx in range(1, n_files + 1):
        df_file = load_dataset_file(dataset, file_idx, bending2_dataset4)
        if is_test_file(dataset, file_idx):
            dummy_test = pd.concat([dummy_test, df_file], axis=0, ignore_index=True)
        else:
            dummy_train = pd.concat([dummy_train, df_file], axis=0, ignore_index=True)

    dummy_test.drop(index=0, inplace=True)
    dummy_train.drop(index=0, inplace=True)
    dummy_test.reset_index(drop=True, inplace=True)
    dummy_train.reset_index(drop=True, inplace=True)

    print([f'{dataset}_test', f'{dataset}_train'])
    globals()[f'{dataset}_test'] = copy.deepcopy(dummy_test)
    globals()[f'{dataset}_train'] = copy.deepcopy(dummy_train)

    AERM_test = pd.concat([AERM_test, dummy_test], axis=0, ignore_index=True)
    AERM_train = pd.concat([AERM_train, dummy_train], axis=0, ignore_index=True)

print('Testing  set = AERM_test ', AERM_test.shape)
print('Training set = AERM_train ', AERM_train.shape)

warnings.simplefilter(action='ignore', category=FutureWarning)

def extract_split_features(split_count):
    col_dict = {f'{stat}{seg}': [np.nan]
                for stat in STAT_COLUMNS
                for seg in range(1, 6 * split_count + 1)}
    col_dict['label_class'] = np.nan
    col_dict['test_train'] = np.nan
    df_features = pd.DataFrame(col_dict).dropna()

    for dataset in DATASETS:
        n_files = get_file_count(dataset)
        for file_idx in range(1, n_files + 1):
            df_file = load_dataset_file(dataset, file_idx, bending2_dataset4)
            row = []
            for segment in np.array_split(df_file, split_count):
                desc = pd.DataFrame(segment).describe().rename(index=RENAME_MAP)
                for stat in STAT_COLUMNS:
                    for col_i in range(6):
                        row.append(float(desc.iloc[:, 1:].loc[stat].iloc[col_i]))

            row.append(dataset)
            row.append('test' if is_test_file(dataset, file_idx) else 'train')
            df_features.loc[len(df_features)] = row

    return df_features

df_time_features = extract_split_features(1)
df_time_features.insert(0, 'Instance', df_time_features.index + 1)
print(df_time_features)

# Bootstrap confidence intervals for standard deviation of each feature
feature_cols = [c for c in df_time_features.columns
                if c not in ('Instance', 'label_class', 'test_train')]

lower_limits, upper_limits = {}, {}
for col in feature_cols:
    bootstrap_stds = [float(np.random.choice(df_time_features[col], len(df_time_features), replace=True).std())
                      for _ in range(1000)]
    lower_limits[col] = [float(np.percentile(bootstrap_stds, 5))]
    upper_limits[col] = [float(np.percentile(bootstrap_stds, 95))]

df_lower = pd.DataFrame(lower_limits)
df_upper = pd.DataFrame(upper_limits)
df_ci = pd.concat([df_lower, df_upper], axis=0).reset_index(drop=True).T
df_ci.rename(columns={0: 'Lower_Limit', 1: 'Upper_Limit'}, inplace=True)
df_ci = pd.concat([pd.DataFrame(df_time_features[feature_cols].describe().loc['std']), df_ci], axis=1)

plt.figure(figsize=(17, 8))
for i in range(len(df_ci)):
    plt.fill_between([i - 0.35, i + 0.35], df_ci['Lower_Limit'].iloc[i], df_ci['Upper_Limit'].iloc[i],
                     alpha=0.3, color='green')
sns.scatterplot(x=df_ci.index, y=df_ci['Upper_Limit'], color='red', label='upper_Limit')
sns.scatterplot(x=df_ci.index, y=df_ci['Lower_Limit'], color='blue', label='lower_Limit')
plt.xticks(rotation=60)
plt.xticks(np.arange(len(df_ci.index)), df_ci.index)
plt.title('Bootstrap Confidence Interval of Features')
plt.xlabel('Features')
plt.ylabel('Confidence Interval')
plt.show()
