from typing import Dict

import numpy as np
import pandas as pd


REFERENCE_DATE = pd.Timestamp("2025-12-31")


def stable_softmax(scores: np.ndarray) -> np.ndarray:
    shifted_scores = scores - np.max(scores, axis=1, keepdims=True)
    exp_scores = np.exp(shifted_scores)
    return exp_scores / exp_scores.sum(axis=1, keepdims=True)


def attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray) -> np.ndarray:
    """Compute scaled dot-product attention."""
    key_dimension = K.shape[1]
    attention_scores = np.dot(Q, K.T) / np.sqrt(key_dimension)
    attention_weights = stable_softmax(attention_scores)
    return np.dot(attention_weights, V)


def load_legislators() -> pd.DataFrame:
    return pd.read_csv("legislators.csv")


def count_legislators_by_party() -> Dict[str, int]:
    legislators = load_legislators()
    return {
        party: int((legislators["party"] == party).sum())
        for party in ["Democrat", "Independent", "Republican"]
    }


def average_age(state_code: str, party: str) -> float:
    legislators = load_legislators()
    matching_legislators = legislators[
        (legislators["state"] == state_code) &
        (legislators["party"] == party)
    ].copy()

    birthdays = pd.to_datetime(matching_legislators["birthday"])
    ages = REFERENCE_DATE.year - birthdays.dt.year

    return round(float(ages.mean()), 2)
