import copy
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import pandas_ta as ta
import torch
import torch.nn as nn
import yfinance as yf
from sklearn.preprocessing import LabelEncoder, StandardScaler
from torch.utils.data import DataLoader, TensorDataset


STOCK_SYMBOLS = [
    "SHRIRAMFIN.NS", "EICHERMOT.NS", "TCS.NS", "TATASTEEL.NS", "VBL.NS",
    "KOTAKBANK.NS", "TITAN.NS", "SBILIFE.NS", "APOLLOHOSP.NS", "BAJAJFINSV.NS",
    "RELIANCE.NS", "NESTLEIND.NS", "TECHM.NS", "SUNPHARMA.NS", "TRENT.NS",
    "WIPRO.NS", "BEL.NS", "GRASIM.NS", "JIOFIN.NS", "BAJFINANCE.NS",
    "POWERGRID.NS", "ADANIPORTS.NS", "M&M.NS", "SBIN.NS", "ULTRACEMCO.NS",
    "AXISBANK.NS", "ETERNAL.NS", "TATAMOTORS.NS", "VEDL.NS", "BAJAJHFL.NS",
    "COALINDIA.NS", "HDFCBANK.NS", "BHARTIARTL.NS", "INFY.NS", "TATACONSUM.NS",
]


def download_stock_history(symbols, output_file="stock_data.csv"):
    end_date = datetime.today()
    start_date = end_date - timedelta(days=365 * 5)
    frames = []

    for symbol in symbols:
        history = yf.download(symbol, start=start_date, end=end_date, progress=False)
        if history.empty:
            continue

        history = history.reset_index()
        history.columns = [str(col).lower().replace(" ", "_") for col in history.columns]
        history["rsi"] = ta.rsi(history["close"], length=14)
        history["sma_10"] = ta.sma(history["close"], length=10)
        history["sma_30"] = ta.sma(history["close"], length=30)
        history["stock"] = symbol.split(".")[0].lower()
        frames.append(history)

    stock_frame = pd.concat(frames, ignore_index=True)
    stock_frame.sort_values(["stock", "date"], inplace=True)
    stock_frame["target"] = stock_frame.groupby("stock")["close"].pct_change().shift(-1) * 100
    stock_frame.dropna(subset=["target"], inplace=True)
    stock_frame.reset_index(drop=True, inplace=True)
    stock_frame.to_csv(output_file, index=False)
    return stock_frame


def prepare_stock_data(csv_path="stock_data.csv", train_fraction=0.8):
    data = pd.read_csv(csv_path)

    encoder = LabelEncoder()
    data["stock_id"] = encoder.fit_transform(data["stock"])
    total_stocks = len(encoder.classes_)

    numerical_columns = [
        column for column in data.columns
        if column not in ["date", "stock", "stock_id", "target"]
    ]

    data["train_data"] = False
    for _, group in data.groupby("stock_id"):
        sorted_group = group.sort_values("date")
        split_index = int(len(sorted_group) * train_fraction)
        data.loc[sorted_group.index[:split_index], "train_data"] = True

    train_frame = copy.deepcopy(data[data["train_data"]])
    validation_frame = copy.deepcopy(data[~data["train_data"]])

    scaler = StandardScaler()
    train_frame[numerical_columns] = scaler.fit_transform(train_frame[numerical_columns])
    validation_frame[numerical_columns] = scaler.transform(validation_frame[numerical_columns])

    return train_frame, validation_frame, numerical_columns, total_stocks


def build_windows(frame, numerical_columns, window_size):
    numerical_inputs = []
    stock_inputs = []
    targets = []

    for stock_id, group in frame.groupby("stock_id"):
        group = group.sort_values("date")
        numerical_values = group[numerical_columns].values
        stock_values = group["stock_id"].values
        target_values = group["target"].values

        for start in range(len(group) - window_size):
            end = start + window_size
            numerical_inputs.append(numerical_values[start:end])
            stock_inputs.append(stock_values[start:end])
            targets.append(target_values[end])

    x_num = torch.tensor(np.array(numerical_inputs), dtype=torch.float32)
    x_cat = torch.tensor(np.array(stock_inputs), dtype=torch.long)
    y = torch.tensor(np.array(targets), dtype=torch.float32)
    return x_num, x_cat, y


class StockForecastModel(nn.Module):
    def __init__(self, input_size, hidden_size, total_stocks, conv_channels=50):
        super().__init__()
        self.stock_embedding = nn.Embedding(total_stocks, 5)
        self.input_projection = nn.Linear(input_size + 5, 32)
        self.feature_extractor = nn.Sequential(
            nn.Conv1d(32, conv_channels, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Dropout(0.3),
        )
        self.normalization = nn.LayerNorm(conv_channels)
        self.recurrent_layer = nn.LSTM(
            conv_channels,
            hidden_size,
            num_layers=1,
            bidirectional=False,
            batch_first=True,
        )
        self.output_layer = nn.Linear(hidden_size, 1)

    def forward(self, numerical_features, stock_ids):
        embedded_stock = self.stock_embedding(stock_ids)
        features = torch.cat([numerical_features, embedded_stock], dim=-1)

        features = self.input_projection(features)
        features = features.permute(0, 2, 1)
        features = self.feature_extractor(features)
        features = features.permute(0, 2, 1)
        features = self.normalization(features)

        sequence_output, _ = self.recurrent_layer(features)
        predictions = self.output_layer(sequence_output)
        return predictions


def symmetric_mape(predictions, targets, epsilon=1e-8):
    denominator = (torch.abs(targets) + torch.abs(predictions)) / 2.0
    return torch.mean(torch.abs(targets - predictions) / (denominator + epsilon)) * 100


def train_epoch(model, loader, optimizer, device):
    model.train()
    losses = []

    for x_num, x_cat, y in loader:
        x_num = x_num.to(device)
        x_cat = x_cat.to(device)
        y = y.to(device)

        optimizer.zero_grad()
        prediction = model(x_num, x_cat)[:, -1, 0]
        loss = symmetric_mape(prediction, y)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()
        losses.append(loss.item())

    return float(np.mean(losses))


def evaluate(model, loader, device):
    model.eval()
    losses = []

    with torch.no_grad():
        for x_num, x_cat, y in loader:
            x_num = x_num.to(device)
            x_cat = x_cat.to(device)
            y = y.to(device)

            prediction = model(x_num, x_cat)[:, -1, 0]
            loss = symmetric_mape(prediction, y)
            losses.append(loss.item())

    return float(np.mean(losses))


if __name__ == "__main__":
    download_stock_history(STOCK_SYMBOLS)

    train_data, val_data, numerical_cols, stock_count = prepare_stock_data()
    x_train_num, x_train_cat, y_train = build_windows(train_data, numerical_cols, 60)
    x_val_num, x_val_cat, y_val = build_windows(val_data, numerical_cols, 60)

    train_loader = DataLoader(
        TensorDataset(x_train_num, x_train_cat, y_train),
        batch_size=64,
        shuffle=True,
    )
    val_loader = DataLoader(
        TensorDataset(x_val_num, x_val_cat, y_val),
        batch_size=64,
        shuffle=False,
    )

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = StockForecastModel(x_train_num.shape[2], hidden_size=64, total_stocks=stock_count)
    model = model.to(device)

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=0.0007950684276944156,
        weight_decay=1.3786320894325623e-05,
    )

    for epoch in range(1, 101):
        train_loss = train_epoch(model, train_loader, optimizer, device)
        val_loss = evaluate(model, val_loader, device)
        print(f"epoch : {epoch}/100, Train Loss is {train_loss}, Val Loss is {val_loss}")
