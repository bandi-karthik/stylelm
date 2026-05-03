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
