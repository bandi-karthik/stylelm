import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import timedelta, datetime
import pandas_ta as ta
import copy
import numpy as np
from sklearn.preprocessing import LabelEncoder
from torch.utils.data import TensorDataset, DataLoader
import torch 
import torch.nn as nn
from sklearn.preprocessing import StandardScaler
import optuna
from datetime import datetime, timedelta

def get_stock_data():
    stocks = [
        'SHRIRAMFIN.NS','EICHERMOT.NS','TCS.NS','TATASTEEL.NS','VBL.NS',
        'KOTAKBANK.NS','TITAN.NS','SBILIFE.NS','APOLLOHOSP.NS','BAJAJFINSV.NS',
        'RELIANCE.NS','NESTLEIND.NS','TECHM.NS','SUNPHARMA.NS','TRENT.NS',
        'WIPRO.NS','BEL.NS','GRASIM.NS','JIOFIN.NS','BAJFINANCE.NS',
        'POWERGRID.NS','ADANIPORTS.NS','M&M.NS','SBIN.NS','ULTRACEMCO.NS',
        'AXISBANK.NS','ETERNAL.NS','TATAMOTORS.NS','VEDL.NS','BAJAJHFL.NS',
        'COALINDIA.NS','HDFCBANK.NS','BHARTIARTL.NS','INFY.NS','TATACONSUM.NS',
        'HCLTECH.NS','HEROMOTOCO.NS','JSWSTEEL.NS','ADANIENT.NS','NTPC.NS',
        'SOUTHBANK.NS','VMM.NS','IOC.NS','LT.NS','ONGC.NS','INDUSINDBK.NS',
        'ICICIBANK.NS','CIPLA.NS','HINDALCO.NS','MARUTI.NS','DRREDDY.NS',
        'ITC.NS','FEDERALBNK.NS','BAJAJ-AUTO.NS','HDFCLIFE.NS','TATAPOWER.NS',
        'HINDUNILVR.NS','ASIANPAINT.NS'
    ]

    end_date   = datetime.now() - timedelta(days=1)
    start_date = end_date - timedelta(days=365*2)

    idx_map = {'^NSEI':'nse'}
    df_index = None
    for sym,label in idx_map.items():
        tmp = yf.Ticker(sym).history(start=start_date, end=end_date, actions=False).reset_index()
        tmp['date'] = tmp['Date'].dt.date
        tmp = tmp[['date','High','Low']].rename(
            columns={'High':f'{label}_high','Low':f'{label}_low'}
        )
        df_index = tmp if df_index is None else df_index.merge(tmp, on='date')

    all_stocks = []
    for stk in stocks:
        df = yf.Ticker(stk).history(start=start_date, end=end_date, actions=False).reset_index()
        df['date'] = df['Date'].dt.date
        df = df[['date','Open','High','Low','Close','Volume']].rename(
            columns={'Open':'open','High':'high','Low':'low','Close':'close','Volume':'volume'}
        )

        df['ma_5']   = df['close'].rolling(5).mean()
        df['ma_10']  = df['close'].rolling(10).mean()
        df['ma_20']  = df['close'].rolling(20).mean()

        df['rsi_5']  = ta.rsi(df['close'], length=5)

        macd_df      = ta.macd(df['close'], fast=12, slow=26, signal=9)
        df['macd_hist'] = macd_df['MACDh_12_26_9']

        bb_df        = ta.bbands(df['close'], length=20, std=2)
        df['bb_upper']  = bb_df['BBU_20_2.0']
        df['bb_middle'] = bb_df['BBM_20_2.0']
        df['bb_lower']  = bb_df['BBL_20_2.0']

        df['atr_14'] = ta.atr(df['high'], df['low'], df['close'], length=14)

        df['typical_price'] = (df['high'] + df['low'] + df['close']) / 3
        vol_cum = df['volume'].groupby(df['date']).cumsum()
        tp_vol_cum = (df['typical_price'] * df['volume']).groupby(df['date']).cumsum()
        df['vwap'] = tp_vol_cum / vol_cum
        df.drop(columns='typical_price', inplace=True)

        df = df.dropna().merge(df_index, on='date')
        df['stock'] = stk.split('.')[0].lower()
        all_stocks.append(df)


    df_stock = pd.concat(all_stocks, ignore_index=True)
    df_stock.sort_values(['stock','date'], inplace=True)
    df_stock['target'] = (df_stock.groupby('stock')['close']
                                  .pct_change()
                                  .shift(-1) * 100)
    df_stock.dropna(subset=['target'], inplace=True)
    df_stock.reset_index(drop=True, inplace=True)

    df_stock.to_csv('stock_data.csv', index=False)

get_stock_data()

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

class stock(nn.Module):
    def __init__(self,inp, hidden, out=50):
        super().__init__()
        self.embed = nn.Embedding(num_embeddings=total_stocks,embedding_dim=5)

        self.initial =  nn.Linear(inp+5,32)

        self.seq    =     nn.Sequential(nn.Conv1d(in_channels=32, out_channels=out, kernel_size=3, padding=1),
                                        nn.ReLU(),
                                        nn.Dropout(0.3))
        
        self.norm = nn.LayerNorm(out)
        
        self.lstm = nn.LSTM(out,hidden,num_layers=1,bidirectional=False,batch_first=True)
        self.out = nn.Linear(hidden,1)

    def forward(self, x_num, x_cat):

        x = self.embed(x_cat)

        x = torch.cat([x_num,x],dim=-1)

    
        x = self.initial(x)
        x= x.permute(0,2,1)
        x = self.seq(x)

        x = x.permute(0,2,1)
        x = self.norm(x)
        x, hidden = self.lstm(x)
        x = self.out(x)

        return x
    

    

model = stock(x_train_num.shape[2], 64)

model= model.cuda()

total_epochs = 100
patience = 10
best_val_mape = float('inf')
patience_counter = 0

optimizer = torch.optim.AdamW(model.parameters(), lr=0.0007950684276944156, weight_decay=1.3786320894325623e-05)

scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer,mode='min',factor=0.5997298829503268,patience=1)

def loss_model(y_pred, y_true, epsilon=1e-8):
    denominator = (torch.abs(y_true) + torch.abs(y_pred)) / 2.0
    return torch.mean(torch.abs(y_true - y_pred) / (denominator + epsilon)) * 100

#loss_model = nn.MSELoss()

all_epochs = []
all_train_loss = []
all_val_loss = []
all_val_pct = []

for epoch in range(1,total_epochs+1):
    model.train()

    current_loss = []

    for x_num, x_cat, y in data_train:

        # print(x_num.shape)
        # print(x_cat.shape)

        optimizer.zero_grad()
        x_num , x_cat, y = x_num.cuda(), x_cat.cuda(), y.cuda()

        y_pred = model(x_num,x_cat)

        y_pred = y_pred[:,-1,0]

        loss = loss_model(y_pred, y)

        loss.backward()

        optimizer.step()

        current_loss.append(loss.item())

    val_loss = []
    torch.nn.utils.clip_grad_norm_(model.parameters(),max_norm=1.0)
    model.eval()

    with torch.no_grad():
        for x_num_val , x_cat_val, y in data_val:
            x_num_val , x_cat_val, y = x_num_val.cuda() , x_cat_val.cuda(), y.cuda()

            y_val_pred = model(x_num_val, x_cat_val)

            y_val_pred = y_val_pred[:,-1,0]

            L = loss_model(y_val_pred,y)



            val_loss.append(L.item())
   

            
    
    avg_curr_loss = np.mean(current_loss)
    avg_val_loss = np.mean(val_loss)


    #scheduler.step(avg_val_loss)

    if epoch%1 ==0:

        print(f'epoch : {epoch}/{total_epochs}, Train Loss is {avg_curr_loss}, Val Loss is {avg_val_loss}')

        all_epochs.append(epoch)
        all_train_loss.append(avg_curr_loss)
        all_val_loss.append(avg_val_loss)





    # if avg_val_loss < best_val_mape:
    #     best_val_mape = avg_val_loss
    #     patience_counter = 0
    #     torch.save(model.state_dict(), 'best_model.pt')  # save the best‐so‐far
    # else:
    #     patience_counter += 1

    # if patience_counter >= patience:
    #     print(f"\nEarly stopping at epoch {epoch} (no improvement in last {patience} epochs).")
    #     break

import torch
import torch.nn as nn
import pytorch_lightning as pl
from torch.utils.data import TensorDataset, DataLoader


class StockLightningModule(pl.LightningModule):
    def __init__(self, inp, hidden, out=50, total_stocks=100, lr=1e-3):
        super().__init__()
        self.save_hyperparameters()
        self.embed = nn.Embedding(num_embeddings=total_stocks, embedding_dim=5)
        self.initial = nn.Linear(inp + 5, 32)
        self.seq = nn.Sequential(
            nn.Conv1d(in_channels=32, out_channels=out, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Dropout(0.3)
        )
        self.norm = nn.LayerNorm(out)
        self.lstm = nn.LSTM(out, hidden, num_layers=1, bidirectional=False, batch_first=True)
        self.out = nn.Linear(hidden, 1)
        self.criterion = nn.MSELoss()

    def forward(self, x_num, x_cat):
        x = self.embed(x_cat)
        x = torch.cat([x_num, x], dim=-1)
        x = self.initial(x)
        x = x.permute(0, 2, 1)
        x = self.seq(x)
        x = x.permute(0, 2, 1)
        x = self.norm(x)
        x, _ = self.lstm(x)
        x = self.out(x)
        return x

    def training_step(self, batch, batch_idx):
        x_num, x_cat, y = batch
        preds = self(x_num, x_cat)
        loss = self.criterion(preds, y)
        self.log("train_loss", loss, prog_bar=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x_num, x_cat, y = batch
        preds = self(x_num, x_cat)
        loss = self.criterion(preds, y)
        self.log("val_loss", loss, prog_bar=True)
        return loss

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=self.hparams.lr)


# create LightningModule
model = StockLightningModule(
    inp=INPUT_SIZE,
    hidden=HIDDEN_SIZE,
    total_stocks=TOTAL_STOCKS,
    lr=1e-3
)

# create Trainer
trainer = pl.Trainer(
    max_epochs=10,
    accelerator="auto", # considered the gpu if avilable , if not cpu, can directly give cpu or gpu in place of auto
)

# fit
trainer.fit(model, data_train, data_val)
