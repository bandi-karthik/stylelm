df= pd.read_csv('stock_data.csv')

# encoding the stocks for later embeding

le = LabelEncoder()
df['stock_id'] = le.fit_transform(df['stock'])
total_stocks = len(le.classes_)

numerical_col = [i for i in df.columns if i not in ['date','stock','stock_id','target']] # ,'target'

numerical = df[numerical_col]

# train and val data

df['train_data'] = False

for idx, data in df.groupby('stock_id'):
    data = data.sort_values(by='date', ascending=True)
    train_sample = int(len(data)*0.8)
    df.loc[data.index[:train_sample],'train_data'] = True 


train_data = copy.deepcopy(df[df['train_data']])
val_data = copy.deepcopy(df[~df['train_data']])


#scale the data

scale = StandardScaler()

train_data[numerical_col] = scale.fit_transform(train_data[numerical_col])
val_data[numerical_col] = scale.transform(val_data[numerical_col])

def window(data_frame,numerical_col,win_size):
    x_num = []
    x_cat = []
    y_target = []

    grouped = data_frame.groupby('stock_id')

    for stock_id, group in grouped:
        group = group.sort_values('date') 

        num_vals = group[numerical_col].values
        cat_vals = group['stock_id'].values
        target_vals = group['target'].values

        for i in range(len(group) - win_size):
            x_num.append(num_vals[i:i+win_size])
            x_cat.append(cat_vals[i:i+win_size])
            y_target.append(target_vals[i+win_size])
    
    x_num = torch.tensor(np.array(x_num), dtype=torch.float32)
    x_cat = torch.tensor(np.array(x_cat), dtype=torch.int64)

    y_target = torch.tensor(np.array(y_target),dtype=torch.float32)

    return x_num, x_cat, y_target


x_train_num, x_train_cat, y_train = window(train_data,numerical_col,60)
x_val_num, x_val_cat, y_val = window(val_data,numerical_col,60)


dataset_train = TensorDataset(x_train_num, x_train_cat, y_train)
data_train = DataLoader(dataset_train, batch_size=64,shuffle=True)

dataset_val = TensorDataset(x_val_num, x_val_cat, y_val)
data_val = DataLoader(dataset_val, batch_size=64,shuffle=False)
