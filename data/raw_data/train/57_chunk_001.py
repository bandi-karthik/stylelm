import numpy as np
import pandas as pd
from typing import Dict


def attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray) -> np.ndarray:

    d = K.shape[1]  # Given  in question is the dimensionality of the key vectors
    a = K.T
    num = np.dot(Q,a)
    din = (d)**0.5
    attention = num/din
    
    soft_num = np.exp(attention)
    soft_din = soft_num.sum(axis=1,keepdims=True) # adding the row values 

    answer = soft_num / soft_din

    return np.dot(answer,V)


def count_legislators_by_party() -> Dict[str, int]:
    df = pd.read_csv('legislators.csv')
    answer = {} 
    answer['Democrat'] = df[df['party'] == 'Democrat'].shape[0]
    answer['Independent'] = df[df['party'] == 'Independent'].shape[0]
    answer['Republican'] = df[df['party'] == 'Republican'].shape[0]

    return answer

#print(count_legislators_by_party())

def average_age(state_code: str, party: str) -> float:
    """
    Returns the average age of legislators from the given state and party.

    Args:
        state_code: A string representing the state abbreviation (e.g., 'CA', 'TX')
        party: A string representing the party name (e.g., 'Democrat', 'Republican')

    Returns:
        A float representing the average age (rounded to 2 decimal places).
    """
    df = pd.read_csv('legislators.csv')
    df = df[(df['state']==state_code) & (df['party']==party)]
    df.loc[:,'birthday'] = df['birthday'].apply(lambda x: pd.to_datetime('2025/12/31').year - pd.to_datetime(x).year)
    
    return round(float(np.mean(df['birthday'])),2)
