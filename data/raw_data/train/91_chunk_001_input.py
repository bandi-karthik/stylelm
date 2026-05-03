import pandas as pd
import numpy as np
import copy
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree, _tree
from sklearn.linear_model import LinearRegression, RidgeCV, LassoCV
from sklearn.metrics import accuracy_score, mean_squared_error as mse
from sklearn.model_selection import cross_val_score, cross_validate
from sklearn.impute import SimpleImputer
from sklearn.decomposition import PCA
from sklearn.feature_selection import RFECV
from skmultilearn.problem_transform import LabelPowerset
from xgboost import XGBRegressor

# Load and preprocess diagnosis dataset
COLUMN_NAMES = ['temperature', 'nausea', 'lumbar_pain', 'urine_pushing',
                'micturition_pains', 'Burning_itch_swelling_urethra',
                'inflammation_decision', 'nephritis_decision']

df = pd.read_csv('../data/diagnosis.data', sep='\t', encoding='utf-16', names=COLUMN_NAMES)
df['temperature'] = df['temperature'].str.replace(',', '.').astype(float)
print('inflammation_decision =', df.inflammation_decision.unique())
print('nephritis_decision =', df.nephritis_decision.unique())

for col in COLUMN_NAMES[1:]:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])

# Multi-label to multi-class using LabelPowerset
features = df[COLUMN_NAMES[:6]]
decisions = df[COLUMN_NAMES[6:]]
powerset = LabelPowerset(DecisionTreeClassifier())
powerset.fit(features, decisions)
tree_model = powerset.classifier
print('The labels are classified to different classes as =', tree_model.classes_)

defined_class = powerset.transform(decisions)
df['defined_class'] = defined_class
CODES = {0: 'Neither', 1: 'Inflammation', 2: 'Nephritis', 3: 'Both'}
df['decsision_name'] = df['defined_class'].map(CODES)

plt.figure(figsize=(10, 6))
plot_tree(tree_model, feature_names=COLUMN_NAMES[:6], filled=True, label='all',
          class_names=df['decsision_name'].unique())
plt.show()

# Print decision tree as code
def tree_to_code(tree, feature_names):
    tree_ = tree.tree_
    feature_name = [feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
                    for i in tree_.feature]

    def recurse(node, depth):
        indent = "  " * depth
        if tree_.feature[node] != _tree.TREE_UNDEFINED:
            name = feature_name[node]
            threshold = tree_.threshold[node]
            print(f"{indent}if {name} <= {threshold}:")
            recurse(tree_.children_left[node], depth + 1)
            print(f"{indent}else:  # if {name} > {threshold}")
            recurse(tree_.children_right[node], depth + 1)
        else:
            print(f"{indent}return {tree_.value[node]}")

    recurse(0, 1)

tree_to_code(tree_model, features.columns)

# Cost-complexity pruning with cross-validation to find best alpha
x = df.iloc[:, :6]
y = df.iloc[:, 8:9]
pruning_path = tree_model.cost_complexity_pruning_path(x, y)
alpha_values = pruning_path.ccp_alphas

scores = []
for alpha in alpha_values:
    cv_result = cross_validate(DecisionTreeClassifier(ccp_alpha=alpha), x, y, cv=5, scoring='accuracy')
    score = round(cv_result['test_score'].mean(), 5)
    print(f'for alpha = {round(alpha, 5)}, we got score of {score}')
    scores.append(score)

plt.scatter(alpha_values, scores)
plt.xlabel('Alpha hyperparameter values')
plt.ylabel('Accuracy Score')
plt.show()

# Fit pruned tree with best alpha (0.0) on full data
best_tree = DecisionTreeClassifier(ccp_alpha=0.0)
best_tree.fit(x, y)
plt.figure(figsize=(10, 6))
plot_tree(best_tree, filled=True, feature_names=x.columns, class_names=df['decsision_name'].unique())
plt.show()
tree_to_code(best_tree, x.columns)
print('accuracy_score using prune tree =', accuracy_score(y, best_tree.predict(x)))

# Load and preprocess communities and crime dataset
FEATURE_NAMES = [
    'state', 'county', 'community', 'communityname', 'fold', 'population', 'householdsize',
    'racepctblack', 'racePctWhite', 'racePctAsian', 'racePctHisp', 'agePct12t21', 'agePct12t29',
    'agePct16t24', 'agePct65up', 'numbUrban', 'pctUrban', 'medIncome', 'pctWWage', 'pctWFarmSelf',
    'pctWInvInc', 'pctWSocSec', 'pctWPubAsst', 'pctWRetire', 'medFamInc', 'perCapInc',
    'whitePerCap', 'blackPerCap', 'indianPerCap', 'AsianPerCap', 'OtherPerCap', 'HispPerCap',
    'NumUnderPov', 'PctPopUnderPov', 'PctLess9thGrade', 'PctNotHSGrad', 'PctBSorMore',
    'PctUnemployed', 'PctEmploy', 'PctEmplManu', 'PctEmplProfServ', 'PctOccupManu',
    'PctOccupMgmtProf', 'MalePctDivorce', 'MalePctNevMarr', 'FemalePctDiv', 'TotalPctDiv',
    'PersPerFam', 'PctFam2Par', 'PctKids2Par', 'PctYoungKids2Par', 'PctTeen2Par',
    'PctWorkMomYoungKids', 'PctWorkMom', 'NumIlleg', 'PctIlleg', 'NumImmig', 'PctImmigRecent',
    'PctImmigRec5', 'PctImmigRec8', 'PctImmigRec10', 'PctRecentImmig', 'PctRecImmig5',
    'PctRecImmig8', 'PctRecImmig10', 'PctSpeakEnglOnly', 'PctNotSpeakEnglWell',
    'PctLargHouseFam', 'PctLargHouseOccup', 'PersPerOccupHous', 'PersPerOwnOccHous',
    'PersPerRentOccHous', 'PctPersOwnOccup', 'PctPersDenseHous', 'PctHousLess3BR', 'MedNumBR',
    'HousVacant', 'PctHousOccup', 'PctHousOwnOcc', 'PctVacantBoarded', 'PctVacMore6Mos',
    'MedYrHousBuilt', 'PctHousNoPhone', 'PctWOFullPlumb', 'OwnOccLowQuart', 'OwnOccMedVal',
    'OwnOccHiQuart', 'RentLowQ', 'RentMedian', 'RentHighQ', 'MedRent', 'MedRentPctHousInc',
    'MedOwnCostPctInc', 'MedOwnCostPctIncNoMtg', 'NumInShelters', 'NumStreet',
    'PctForeignBorn', 'PctBornSameState', 'PctSameHouse85', 'PctSameCity85', 'PctSameState85',
    'LemasSwornFT', 'LemasSwFTPerPop', 'LemasSwFTFieldOps', 'LemasSwFTFieldPerPop',
    'LemasTotalReq', 'LemasTotReqPerPop', 'PolicReqPerOffic', 'PolicPerPop',
    'RacialMatchCommPol', 'PctPolicWhite', 'PctPolicBlack', 'PctPolicHisp', 'PctPolicAsian',
    'PctPolicMinor', 'OfficAssgnDrugUnits', 'NumKindsDrugsSeiz', 'PolicAveOTWorked',
    'LandArea', 'PopDens', 'PctUsePubTrans', 'PolicCars', 'PolicOperBudg',
    'LemasPctPolicOnPatr', 'LemasGangUnitDeploy', 'LemasPctOfficDrugUn', 'PolicBudgPerPop',
    'ViolentCrimesPerPop'
]

NON_PREDICTIVE = ['state', 'county', 'community', 'communityname', 'fold']

df_cc = pd.read_csv('../data/communities.data', header=None, na_values='?', names=FEATURE_NAMES)
df_train_cc = copy.deepcopy(df_cc.iloc[:1495]).drop(columns=NON_PREDICTIVE)
df_test_cc = copy.deepcopy(df_cc.iloc[1495:]).reset_index(drop=True).drop(columns=NON_PREDICTIVE)
print('Train size =', df_train_cc.shape)
print('Test size =', df_test_cc.shape)

# Impute missing values with column mean
imputer = SimpleImputer(strategy='mean')
df_training = pd.DataFrame(imputer.fit_transform(df_train_cc), columns=df_train_cc.columns)
df_testing = pd.DataFrame(imputer.transform(df_test_cc), columns=df_test_cc.columns)

# Correlation heatmap
corr = pd.concat([df_training, df_testing], ignore_index=True).corr()
plt.figure(figsize=(20, 20))
sns.heatmap(corr)
plt.title('Correlation plot of the feature')
plt.show()

# Coefficient of variation analysis — pick top sqrt(128) features
cv_scores = {col: np.std(df_training[col]) / df_training[col].mean() for col in df_training.columns}
df_cv = pd.DataFrame(cv_scores, index=['cv_value']).T.sort_values('cv_value', ascending=False)
df_cv_top = df_cv.head(round(128 ** 0.5))
print(df_cv_top)

sns.pairplot(df_training[df_cv_top.index])
plt.show()

top_cols = list(df_cv_top.index)
plt.figure(figsize=(15, 20))
for i, col in enumerate(top_cols):
    plt.subplot(6, 2, i + 1)
    sns.boxplot(df_training, x=df_training[col])
plt.show()

# Regression models
x_tr = df_training.iloc[:, :122]
y_tr = df_training.iloc[:, 122:]
x_te = df_testing.iloc[:, :122]
y_te = df_testing.iloc[:, 122:]

lr = LinearRegression().fit(x_tr, y_tr)
print('Test Error using least squares =', mse(y_te, lr.predict(x_te)))

ridge = RidgeCV(cv=5).fit(x_tr, y_tr)
print('Best alpha for ridge =', ridge.alpha_)
print('Test Error using Ridge =', mse(y_te, ridge.predict(x_te)))

lasso = LassoCV(max_iter=1500, cv=5).fit(x_tr, y_tr['ViolentCrimesPerPop'])
print('Best alpha for lasso =', lasso.alpha_)
print('Test Error using lasso =', mse(y_te, lasso.predict(x_te)))
left_features = list(x_tr.columns[lasso.coef_ != 0])
print('Features left from lasso:', left_features)
print('Total Features left =', len(left_features))

# Lasso with standardized features
scaler = StandardScaler()
x_tr_scaled = scaler.fit_transform(x_tr)
x_te_scaled = scaler.transform(x_te)
lasso_scaled = LassoCV(max_iter=1500, cv=5).fit(x_tr_scaled, y_tr['ViolentCrimesPerPop'])
print('Test error from lasso after standardised =', mse(y_te, lasso_scaled.predict(x_te_scaled)))
left_scaled = list(x_tr.columns[lasso_scaled.coef_ != 0])
print('Total Features left =', len(left_scaled))

# PCR: sweep number of components with cross-validation
ss = StandardScaler()
x_tr_s = ss.fit_transform(x_tr)
x_te_s = ss.transform(x_te)

component_scores = {}
for n in range(1, len(x_tr.columns) + 1):
    pca = PCA(n_components=n)
    x_pca = pca.fit_transform(x_tr_s)
    cv_res = cross_validate(LinearRegression(), x_pca, y_tr, cv=5, scoring='neg_mean_squared_error')
    component_scores[n] = [abs(np.mean(cv_res['test_score']))]

df_components = pd.DataFrame(component_scores).T.reset_index()
df_components.columns = ['components', 'component_error']
df_components = df_components.sort_values('component_error')
print('Least error =', df_components.iloc[0, 1])
print('Best component =', df_components.iloc[0, 0])
best_m = int(df_components.iloc[0, 0])

pca_best = PCA(n_components=best_m)
x_tr_pca = pca_best.fit_transform(x_tr)
x_te_pca = pca_best.transform(x_te)
y_pcr = LinearRegression().fit(x_tr_pca, y_tr).predict(x_te_pca)
print('Test Error using PCR =', mse(y_te, y_pcr))

# XGBoost: sweep L1 regularization alpha with CV
alpha_values = list(np.logspace(-2, 2, 100))
xgb_errors = {}
for alpha in alpha_values:
    cv_res = cross_validate(XGBRegressor(alpha=alpha, random_state=42), x_tr, y_tr,
                            cv=5, scoring='neg_mean_squared_error')
    xgb_errors[alpha] = [abs(cv_res['test_score'].mean())]

df_xgb = pd.DataFrame(xgb_errors).T.reset_index()
df_xgb.columns = ['L1 Penalty', 'error']
df_xgb = df_xgb.sort_values('error')
print('Least error =', df_xgb.iloc[0, 1])
print('Best alpha (L1 penalty) =', df_xgb.iloc[0, 0])
best_alpha = int(df_xgb.iloc[0, 0])

xgb_final = XGBRegressor(alpha=best_alpha).fit(x_tr, y_tr)
print('Test Error for XGB =', mse(y_te, xgb_final.predict(x_te)))
