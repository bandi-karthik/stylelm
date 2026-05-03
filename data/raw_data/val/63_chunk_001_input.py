import copy
from datetime import datetime, timedelta

import pandas as pd
import pandas_ta as ta
import yfinance as yf

STOCK_SYMBOLS = [
    "SHRIRAMFIN.NS", "EICHERMOT.NS", "TCS.NS", "TATASTEEL.NS", "VBL.NS",
    "KOTAKBANK.NS", "TITAN.NS", "SBILIFE.NS", "APOLLOHOSP.NS", "BAJAJFINSV.NS",
    "RELIANCE.NS", "NESTLEIND.NS", "TECHM.NS", "SUNPHARMA.NS", "TRENT.NS",
    "WIPRO.NS", "BEL.NS", "GRASIM.NS", "JIOFIN.NS", "BAJFINANCE.NS",
]


def load_index_features(start_date, end_date):
    nifty = yf.Ticker("^NSEI").history(start=start_date, end=end_date, actions=False).reset_index()
    nifty["date"] = nifty["Date"].dt.date
    return nifty[["date", "High", "Low"]].rename(columns={"High": "nse_high", "Low": "nse_low"})


def add_technical_indicators(stock_frame):
    stock_frame["ma_5"] = stock_frame["close"].rolling(5).mean()
    stock_frame["ma_10"] = stock_frame["close"].rolling(10).mean()
    stock_frame["ma_20"] = stock_frame["close"].rolling(20).mean()
    stock_frame["rsi_5"] = ta.rsi(stock_frame["close"], length=5)
    stock_frame["macd_hist"] = ta.macd(stock_frame["close"], fast=12, slow=26, signal=9)["MACDh_12_26_9"]
    bands = ta.bbands(stock_frame["close"], length=20, std=2)
    stock_frame["bb_upper"] = bands["BBU_20_2.0"]
    stock_frame["bb_middle"] = bands["BBM_20_2.0"]
    stock_frame["bb_lower"] = bands["BBL_20_2.0"]
    stock_frame["atr_14"] = ta.atr(stock_frame["high"], stock_frame["low"], stock_frame["close"], length=14)
    typical_price = (stock_frame["high"] + stock_frame["low"] + stock_frame["close"]) / 3
    stock_frame["vwap"] = (typical_price * stock_frame["volume"]).groupby(stock_frame["date"]).cumsum() / stock_frame["volume"].groupby(stock_frame["date"]).cumsum()
    return stock_frame


def get_stock_data(output_path="stock_data.csv"):
    end_date = datetime.now() - timedelta(days=1)
    start_date = end_date - timedelta(days=365 * 2)
    index_features = load_index_features(start_date, end_date)
    stock_frames = []

    for symbol in STOCK_SYMBOLS:
        frame = yf.Ticker(symbol).history(start=start_date, end=end_date, actions=False).reset_index()
        frame["date"] = frame["Date"].dt.date
        frame = frame[["date", "Open", "High", "Low", "Close", "Volume"]].rename(
            columns={"Open": "open", "High": "high", "Low": "low", "Close": "close", "Volume": "volume"}
        )
        frame = add_technical_indicators(frame).dropna().merge(index_features, on="date")
        frame["stock"] = symbol.split(".")[0].lower()
        stock_frames.append(frame)

    stock_data = pd.concat(stock_frames, ignore_index=True).sort_values(["stock", "date"])
    stock_data["target"] = stock_data.groupby("stock")["close"].pct_change().shift(-1) * 100
    stock_data.dropna(subset=["target"], inplace=True)
    stock_data.reset_index(drop=True, inplace=True)
    stock_data.to_csv(output_path, index=False)
