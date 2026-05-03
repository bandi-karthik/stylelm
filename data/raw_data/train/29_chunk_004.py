# Actual postive , predicted positive
# -- correctly predicted so it will be true and category is 1(positive)
True_Positive = confusion [1,1]

# actual is negative , predicted is positive
# -- incorrectly predicted so it will be true and category is 0(positive)
False_Positive = confusion [0,1]

# actual positive , predicted negative
# -- incorrectly predicted so it will be false and category is 0(negative)
False_Negative = confusion [1,0]

# actual neagtive , predicted negative
# -- correctly predicted so it will be true and category is 0(negative)
True_Negative = confusion [0,0]

# true positive rate is the total positives predicted in the positive category
# correctly predicted divided by sum of incorrect and correctly predicted in the category of 1
true_positive_rate = (True_Positive/ (True_Positive+False_Negative))
print('True Positive Rate is =',true_positive_rate)

# 98.5 percent of the 1 class labeled records are correctly predicted

# similarly true negative rate is the total negative predicted in the negative category

true_negative_rate = (True_Negative/(True_Negative+False_Positive))
print('True Negative rate is =',true_negative_rate)

# 83.3 percent of the 0 class labeled records are correctly predicted

print('F1_score is ',f1_score(y_test,y_test_pred))

# precision is the percentage measure positive values predicted in total positive values
print('Precision is ', (True_Positive/(True_Positive+False_Positive)))

print(classification_report(y_test,y_test_pred))

df_train.head(int(10/5))

best_test_error_rate = []
train_set_size=[]

def knn_run (sz):
    initial_test_error_rate=[]
    for k_value in range (1,sz,5):
        size_model = knn(n_neighbors=k_value,metric='euclidean')
        size_model.fit(df_size_x_train, df_size_y_train)
        y_test_pred=size_model.predict(x_test)
        test_accuracy = accuracy_score(y_test,y_test_pred)
        initial_test_error_rate.append(1-test_accuracy)
    best_test_error_rate.append(min(initial_test_error_rate))
    
    
for sz in range(10,220,10): #size 
    df_size_0 = df_train[df_train['class']==0].head(int(sz/3)) # N/3 as class 0
    df_size_1 = df_train[df_train['class']==1].head(int(sz-(sz/3))) #N -N/3 as class 1
    df_size_train = pd.concat([df_size_0,df_size_1],axis=0).reset_index(drop=True)
    df_size_x_train = df_size_train.iloc[:,0:6]
    df_size_y_train = df_size_train.iloc[:,6]
    train_set_size.append(sz)
    # calling the function to build the model on this same size of data
    knn_run(sz)

# print(best_test_error_rate)
# print(train_set_size)
plt.plot(train_set_size,best_test_error_rate,color='black',label='Learning Curve')
plt.xlabel('Size of Training Set')
plt.ylabel('Best Test Error')
plt.title('Learning Curve')
plt.legend()
plt.show()
