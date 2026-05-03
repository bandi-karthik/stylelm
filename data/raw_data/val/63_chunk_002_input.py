import numpy as np
import pandas as pd
import torch
from sklearn.preprocessing import LabelEncoder, StandardScaler
from torch.utils.data import DataLoader, TensorDataset


def split_by_stock_history(data_frame, train_ratio=0.8):
    data_frame = data_frame.copy()
    data_frame["train_data"] = False
    for stock_id, group in data_frame.groupby("stock_id"):
        ordered_group = group.sort_values("date")
        split_index = int(len(ordered_group) * train_ratio)
        data_frame.loc[ordered_group.index[:split_index], "train_data"] = True
    return data_frame[data_frame["train_data"]].copy(), data_frame[~data_frame["train_data"]].copy()


def create_windows(data_frame, numerical_columns, window_size):
    numeric_windows, stock_windows, targets = [], [], []
    for stock_id, group in data_frame.groupby("stock_id"):
        group = group.sort_values("date")
        numeric_values = group[numerical_columns].values
        stock_ids = group["stock_id"].values
        target_values = group["target"].values
        for start in range(len(group) - window_size):
            numeric_windows.append(numeric_values[start:start + window_size])
            stock_windows.append(stock_ids[start:start + window_size])
            targets.append(target_values[start + window_size])
    return (
        torch.tensor(np.array(numeric_windows), dtype=torch.float32),
        torch.tensor(np.array(stock_windows), dtype=torch.int64),
        torch.tensor(np.array(targets), dtype=torch.float32),
    )


df = pd.read_csv("stock_data.csv")
encoder = LabelEncoder()
df["stock_id"] = encoder.fit_transform(df["stock"])
total_stocks = len(encoder.classes_)
numerical_col = [col for col in df.columns if col not in ["date", "stock", "stock_id", "target"]]
train_data, val_data = split_by_stock_history(df)
scaler = StandardScaler()
train_data[numerical_col] = scaler.fit_transform(train_data[numerical_col])
val_data[numerical_col] = scaler.transform(val_data[numerical_col])
x_train_num, x_train_cat, y_train = create_windows(train_data, numerical_col, 60)
x_val_num, x_val_cat, y_val = create_windows(val_data, numerical_col, 60)
data_train = DataLoader(TensorDataset(x_train_num, x_train_cat, y_train), batch_size=64, shuffle=True)
data_val = DataLoader(TensorDataset(x_val_num, x_val_cat, y_val), batch_size=64, shuffle=False)
