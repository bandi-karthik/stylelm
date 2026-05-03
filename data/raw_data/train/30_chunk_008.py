# new df for interactions

df_inter = copy.deepcopy(df)

df_inter

interaction_columns = [i for i in df_inter.columns]

# removing dependent variable PE 

interaction_columns.remove('PE')
interaction_columns

possible_interaction = []
for i in range(2,3):
    for j in itertools.combinations(interaction_columns,i):
        possible_interaction.append(list(j))

print(possible_interaction)

interaction_variables=[]
interaction_variables_data = []

for i in possible_interaction :
    b=[1]
    c=''
    for j in range(len(i)):
        b=b* df_inter[i[j]]
        c = c + str(i[j]) + '_'
    interaction_variables.append(c+'interaction')
    interaction_variables_data.append(b)

for i in interaction_variables:
    df_inter[i] = interaction_variables_data[interaction_variables.index(i)]

df_inter.head()

# slecting independet and dependent variables
in_variables = df_inter.loc[:,df_inter.columns !='PE']
dep_variables = df_inter.PE

in_variables = LR.add_constant(in_variables)
model_inter = LR.OLS(dep_variables,in_variables)
model_interaction = model_inter.fit()

print(model_interaction.summary())

df_inter2 = copy.deepcopy(df_inter)

degree2_in = ['AT','V','AP','RH']

for i in degree2_in :
    column_name=i+'^2'
    df_inter2[column_name] = df[i]*df[i]

df_inter2.head(2)
