import torch 
import torch.nn as nn
import torch.nn.functional as F
import math
import lightning.pytorch as pl
from torch.optim.lr_scheduler import OneCycleLR

class MLLM(pl.LightningModule):
    def __init__(self, vocab, dim, pad_idx, max_pos, QKV_dim, heads, num_layers,
        dropout_percentage, learning_rate, wd, ls, pct_start,act, ffn_internal):

        super().__init__()
        self.QKV_dim = QKV_dim
        self.head = heads
        self.pad_idx = pad_idx
        self.num_layers = num_layers
        self.dropout_percentage = dropout_percentage
        self.learning_rate = learning_rate
        self.wd = wd
        self.ls = ls
        self.pct_start = pct_start
        self.act = nn.ReLU() if act == "relu" else nn.GELU()
        self.ffn_internal = ffn_internal

        self.embedtoken = nn.Embedding(
            num_embeddings=vocab, embedding_dim=dim, padding_idx=pad_idx
        )
        self.embedpos = nn.Embedding(
            num_embeddings=max_pos, embedding_dim=dim
        )

        self.dropout = nn.Dropout(self.dropout_percentage)

        self.layers = nn.ModuleList([
            nn.ModuleDict({
                "Q": nn.Linear(dim, QKV_dim * heads),
                "K": nn.Linear(dim, QKV_dim * heads),
                "V": nn.Linear(dim, QKV_dim * heads),
                "headout": nn.Linear(QKV_dim * heads, dim),
                "norm1": nn.LayerNorm(dim),
                "norm2": nn.LayerNorm(dim),
                "FFN": nn.Sequential(
                    nn.Linear(dim, dim * self.ffn_internal),
                    self.act,
                    nn.Linear(dim * self.ffn_internal, dim)
                ),
            }) for _ in range(num_layers)
        ])
