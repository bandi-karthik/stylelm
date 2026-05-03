# finding the large and smallest scale ranges for all labels
# defining some random scales to find the range of values

large_values = [10**i for i in range(0,5)]
small_values = [10**i for i in range(-5,0)]

print('Large Value Results')
print()
svc_model(large_values,large_values,large_small=True)
print()
print('--------------------------------------')
print('Small Value Results')
svc_model(small_values,small_values,large_small=True)

# it is given in the footer scale for these ranges take a set of samples (given example of 20) between the maximum and minimum limit 
penalty_scale = np.logspace(-1,2,20)
kernel_scale = np.linspace(0.1,1,20)

svc_model(penalty_scale,kernel_scale,large_small=False)

# storing values

# scaled features output 
penalty_scale = np.logspace(-1,2,20)
kernel_scale = np.linspace(0.1,1,20)
svc_model(penalty_scale,kernel_scale,scale=True)

def create_data():
        # seperating the independent and dependent variables

        
        x_train = df_train[df_train.columns[~df_train.columns.isin(['Family','Genus','Species'])]]
        y_train = df_train[df_train.columns[df_train.columns.isin(['Family','Genus','Species'])]]

        y_test = df_test[df_test.columns[df_test.columns.isin(['Family','Genus','Species'])]]
        x_test = df_test[df_test.columns[~df_test.columns.isin(['Family','Genus','Species'])]]

        x_train = x_train.drop('RecordID',axis=1)
        x_test = x_test.drop('RecordID',axis=1)

        return x_train, y_train,x_test,y_test
