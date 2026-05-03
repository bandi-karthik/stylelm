import pandas as pd
import numpy as np
from skmultilearn.problem_transform import LabelPowerset
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier as DTC
from sklearn.tree import plot_tree, _tree
import matplotlib.pyplot as plt
from sklearn.model_selection import cross_validate
from sklearn.metrics import accuracy_score
import seaborn as sns
from sklearn.impute import SimpleImputer
import seaborn as sns
from sklearn.linear_model import LinearRegression as LR
from sklearn.metrics import mean_squared_error as mse
from sklearn.linear_model import RidgeCV, LassoCV
import copy
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from xgboost import XGBRegressor as XGBR

# as givien in the diagnosis.names 
# we have 8 columns in total, and there are 2 labels 

column_names = ['temperature','nausea','lumbar_pain','urine_pushing','micturition_pains','Burning_itch_swelling_urethra',
                'inflammation_decision','nephritis_decision']

# reading the data
df = pd.read_csv('../data/diagnosis.data',sep='\t',
                 encoding='utf-16',names=column_names)

df.head()

# correcting the temperature format
df['temperature'] = df['temperature'].str.replace(',','.')

# checking the distinct occurances in the decisions
print('inflamation_decision =', df.inflammation_decision.unique())
print('nephritis_decision =', df.nephritis_decision.unique())

# as there are two distinnct 
# the combinations can be yes : yes , no : no, yes : no, no : yes
# converting the data to numerical from categorical objects
df.dtypes
df['temperature'] = df['temperature'].astype(float)
for i in column_names[1:]:
    encoder = LabelEncoder()
    df[i] = encoder.fit_transform(df[i])
df.head()

df.dtypes

# using labelpowereset to convert the multilabel to multiclass

features = df[column_names[:6]]
decisions = df[column_names[6:]]

powerset = LabelPowerset(DTC())
powerset.fit(features,decisions)
tree_model = powerset.classifier

print('The labels are classifed to different clases as =', tree_model.classes_)

# assign the clases accordingly to the combinations 
defined_class = powerset.transform(decisions)
df['defined_class'] = defined_class
df.head()

# assigning the decision name 
# from the above 00 : None , 01 : Inflammation , 10 : Nephritis, 11 : Both
# which equals 1 : None , 1 : Inflammation , 2 : Nephritis , 3 : Both
codes = {0 : 'Neither', 1 : 'Inflammation', 2 : 'Nephritis', 3 : 'Both'} # This is not random, this is from the observation of labelowerset only
df['decsision_name'] = df.apply(lambda x: codes[x.defined_class] ,axis=1)

plt.figure(figsize=(10,6))
plot_tree(tree_model,feature_names=column_names[:6],filled=True,label='all',class_names=df['decsision_name'].unique())
plt.show()

def tree_to_code(tree, feature_names):
	tree_ = tree.tree_
	feature_name = [
		feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
		for i in tree_.feature
	]
	def recurse(node, depth):
		indent = "  " * depth
		if tree_.feature[node] != _tree.TREE_UNDEFINED:
			name = feature_name[node]
			threshold = tree_.threshold[node]
			print("{}if {} <= {}:".format(indent, name, threshold))
			recurse(tree_.children_left[node], depth + 1)
			print("{}else:  # if {} > {}".format(indent, name, threshold))
			recurse(tree_.children_right[node], depth + 1)
		else:
			print("{}return {}".format(indent, tree_.value[node]))

	recurse(0, 1)

tree_to_code(tree_model,features.columns)

# req performing : need a big tree, set of alpha values , cross validate to find the best alpha, and use on the full data and get the tree.

df.head()

x = df.iloc[:,:6]
y = df.iloc[:,8:9]

# using the above build tree_model where the gini has become 0, whic means the regions splits got stopped when they are pure.

prune = tree_model.cost_complexity_pruning_path(x,y)

alpha_values = prune.ccp_alphas

print(alpha_values)

# finding the best hyperparameter 
# using 5 fold cross validation 

scores =[]
for i in alpha_values:
    tree_check = DTC(ccp_alpha=i)
    cross = cross_validate(tree_check,x,y,cv=5,scoring='accuracy')
    print(f' for alpha = {round(i,5)}, we got score of {round(cross['test_score'].mean(),5)}')
    scores.append(round(cross['test_score'].mean(),5))

plt.scatter(alpha_values,scores)
plt.xlabel('Alpha hyperparameter values')
plt.ylabel('Accuracy Score')
plt.show()

# building the Tree with the best alpha on complete data

prune_tree = DTC(ccp_alpha=0.0)
prune_tree.fit(x,y)
plt.figure(figsize=(10,6))
plot_tree(prune_tree,filled=True,feature_names=x.columns,class_names=df['decsision_name'].unique())
plt.show()

tree_to_code(prune_tree,x.columns)

# accuracy score
y_pred = prune_tree.predict(x)
print('accuracy_score using prune tree=', accuracy_score(y,y_pred))

feature_names = ['state','county','community','communityname','fold','population','householdsize','racepctblack','racePctWhite',
'racePctAsian','racePctHisp','agePct12t21','agePct12t29','agePct16t24','agePct65up','numbUrban','pctUrban',
'medIncome','pctWWage','pctWFarmSelf','pctWInvInc','pctWSocSec','pctWPubAsst','pctWRetire','medFamInc','perCapInc',
'whitePerCap','blackPerCap','indianPerCap','AsianPerCap','OtherPerCap','HispPerCap','NumUnderPov',
'PctPopUnderPov','PctLess9thGrade','PctNotHSGrad','PctBSorMore','PctUnemployed','PctEmploy','PctEmplManu',
'PctEmplProfServ','PctOccupManu','PctOccupMgmtProf','MalePctDivorce','MalePctNevMarr','FemalePctDiv',
'TotalPctDiv','PersPerFam','PctFam2Par','PctKids2Par','PctYoungKids2Par','PctTeen2Par','PctWorkMomYoungKids',
'PctWorkMom','NumIlleg','PctIlleg','NumImmig','PctImmigRecent','PctImmigRec5','PctImmigRec8',
'PctImmigRec10','PctRecentImmig','PctRecImmig5','PctRecImmig8','PctRecImmig10','PctSpeakEnglOnly',
'PctNotSpeakEnglWell','PctLargHouseFam','PctLargHouseOccup','PersPerOccupHous','PersPerOwnOccHous','PersPerRentOccHous',
'PctPersOwnOccup','PctPersDenseHous','PctHousLess3BR','MedNumBR','HousVacant','PctHousOccup','PctHousOwnOcc',
'PctVacantBoarded','PctVacMore6Mos','MedYrHousBuilt','PctHousNoPhone','PctWOFullPlumb','OwnOccLowQuart',
'OwnOccMedVal','OwnOccHiQuart','RentLowQ','RentMedian','RentHighQ','MedRent','MedRentPctHousInc','MedOwnCostPctInc',
'MedOwnCostPctIncNoMtg','NumInShelters','NumStreet','PctForeignBorn','PctBornSameState','PctSameHouse85',
'PctSameCity85','PctSameState85','LemasSwornFT','LemasSwFTPerPop','LemasSwFTFieldOps','LemasSwFTFieldPerPop',
'LemasTotalReq','LemasTotReqPerPop','PolicReqPerOffic','PolicPerPop','RacialMatchCommPol','PctPolicWhite',
'PctPolicBlack','PctPolicHisp','PctPolicAsian','PctPolicMinor','OfficAssgnDrugUnits','NumKindsDrugsSeiz',
'PolicAveOTWorked','LandArea','PopDens','PctUsePubTrans','PolicCars','PolicOperBudg','LemasPctPolicOnPatr',
'LemasGangUnitDeploy','LemasPctOfficDrugUn','PolicBudgPerPop','ViolentCrimesPerPop']

df_cc = pd.read_csv('../data/communities.data',header=None,na_values='?',names=feature_names)
df_cc

# splitting the train and test data

df_train = df_cc.iloc[0:1495,:]
df_test = df_cc.iloc[1495:,:]
df_test.reset_index(drop=True,inplace=True)
print('Train size = ',df_train.shape)
print('Test size =',df_test.shape)

# removing the non predictive
df_train=copy.deepcopy(df_train)
df_test=copy.deepcopy(df_test)
df_train.drop(['state','county','community','communityname','fold'],axis=1,inplace=True)

df_test.drop(['state','county','community','communityname','fold'],axis=1,inplace=True)

df_train.isna().sum()

df_test.isna().sum()

# replacing the nan values with mean of the feature

# using normal for loop

# for i in df_training.columns:
#     df_training[i]= df_training[i].fillna(df_training[i].mean())

# using simpleimputer 
impute = SimpleImputer(strategy = 'mean')
df_training = pd.DataFrame(impute.fit_transform(df_train),columns=list(df_train.columns))
df_testing = pd.DataFrame(impute.transform(df_test),columns=list(df_test.columns))

df_train.columns

correlation = pd.concat([df_training,df_testing],ignore_index=True).corr()
plt.figure(figsize=(20,20))
sns.heatmap(correlation)
plt.title('Correlaton plot of the feature')
plt.show()

column_cv = {}
for i in df_training.columns:
    CV = np.std(df_training[i]) / df_training[i].mean()
    column_cv[i] = [float(CV)]
print(column_cv)

# sorting the values on decending to pick the highest CV

df_cv = pd.DataFrame(column_cv).T
df_cv.columns = ['cv_value']
df_cv=df_cv.sort_values(by='cv_value',ascending=False) # descending the values to pick the highest
df_cv_high = df_cv.head(round((128)**0.5)) # picking to top (128)**0.5 features
df_cv_high

# plotting scatter plot
sns.pairplot(data=df_training[df_cv_high.index])
plt.show()

req_columns = list(df_cv_high.index)
a=0
plt.figure(figsize=(15,20))
for i in req_columns:
    plt.subplot(6,2,a+1)
    a=a+1
    sns.boxplot(df_training,x=df_training[i])
plt.show()

df_training.shape

x = df_training.iloc[:,:122]
y = df_training.iloc[:,122:]

x_test = df_testing.iloc[:,:122]
y_test = df_testing.iloc[:,122:]

linear_model = LR().fit(x,y)

y_pred = linear_model.predict(x_test)

print('Test Error using least squares =', mse(y_test,y_pred))

ridge_model = RidgeCV(cv=5).fit(x,y)

ridge_pred = ridge_model.predict(x_test)

print('Best reg value alpha for ridge = ', ridge_model.alpha_)

print('Test Error using Ridge = ',mse(y_test,ridge_pred))

lasso_model = LassoCV(max_iter=1500,cv=5).fit(x,y['ViolentCrimesPerPop'])

lasso_pred = lasso_model.predict(x_test)

print('Best reg value alpha for lasso = ', lasso_model.alpha_)

print('Test Error using lasso = ',mse(y_test,lasso_pred))
print()
print('Features left from lasso ')
print(list(x.columns[list(lasso_model.coef_ !=0)]))
left_over1=list(x.columns[list(lasso_model.coef_ !=0)])
print('Total Features left =',len(left_over1))

# standardizing the feautures
s = StandardScaler()
x_train_scale = s.fit_transform(x)
x_test_scale = s.transform(x_test)

lasso_model_scale = LassoCV(max_iter=1500,cv=5).fit(x_train_scale,y['ViolentCrimesPerPop'])
lasso_scale_pred = lasso_model_scale.predict(x_test_scale)

print('Best reg value alpha for lasso = ', lasso_model_scale.alpha_)
print('Test error from lasso after standardised =', mse(y_test,lasso_scale_pred))
print()
print('Features left from lasso after standardizing')
print(list(x.columns[list(lasso_model_scale.coef_ !=0)]))
left_over2=list(x.columns[list(lasso_model_scale.coef_ !=0)])
print('Total Features left =',len(left_over2))

# scaling the data as PCA depedents on data variability 

component_score ={}

ss = StandardScaler()

x_train_s = ss.fit_transform(x)
x_test_s = ss.transform(x_test)

m_vector = list(range(1,len(x.columns)+1)) # as we know that number of features = number of components, traversing till the count of features

for i in m_vector :
    principle = PCA(n_components=i)
    pca_x = principle.fit_transform(x_train_s)

    LR_model = LR()
    cross_pca = cross_validate(LR_model,pca_x,y,cv=5,scoring='neg_mean_squared_error')
    component_score[i] = [abs(np.mean(cross_pca['test_score']))]

components_df = pd.DataFrame(component_score).T

components_df.reset_index(inplace=True)
components_df.columns = ['components','component_error']
components_df = components_df.sort_values(by='component_error',ascending=True)
components_df

print('The least error is =', list(components_df.iloc[0])[1])
print('The Best component =', list(components_df.iloc[0])[0])
Best_M = int(list(components_df.iloc[0])[0]) # picking the least error

# fitting the PCR using the best M (obtained on tuning using cv) on full data
model_pca = PCA(n_components = Best_M)
lr_model = LR()
x_train_scaled_pca = model_pca.fit_transform(x)
x_test_scaled_pca = model_pca.transform(x_test)

y_pred_pcr = lr_model.fit(x_train_scaled_pca,y).predict(x_test_scaled_pca)

print('Test Error using PCR =', mse(y_test,y_pred_pcr))

xgb_alpha = {}
alpha_set = [i for i in np.logspace(-2,2,100)] # using log values starting from 10 power -2 to 10 power 2
for i in alpha_set:
    xgb_model = XGBR(alpha=i,random_state=42)
    cross_xgb = cross_validate(xgb_model,x,y,cv=5,scoring='neg_mean_squared_error')
    xgb_alpha[i] = [abs(cross_xgb['test_score'].mean())]
    
xgb_df = pd.DataFrame(xgb_alpha).T

xgb_df.reset_index(inplace=True)
xgb_df.columns = ['L1 Penalty','error']
xgb_df = xgb_df.sort_values(by='error',ascending=True)
xgb_df

print('The least error is =', list(xgb_df.iloc[0])[1])
print('The Best alpha (L1 penalty) =', list(xgb_df.iloc[0])[0])
Best_alpha = int(list(xgb_df.iloc[0])[0]) # picking the least error

# using the best alpha to build the tree on full data
xgboost_tree = XGBR(alpha=Best_alpha).fit(x,y)

y_boost_pred = xgboost_tree.predict(x_test)
print('The test Error for XGB is =', mse(y_test,y_boost_pred))
