import math

import lightning.pytorch as pl
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.optim.lr_scheduler import OneCycleLR


class MLLM(pl.LightningModule):
    def __init__(self, vocab, dim, pad_idx, max_pos, qkv_dim, heads, num_layers, dropout, learning_rate, weight_decay, label_smoothing, pct_start, activation, ffn_multiplier):
        super().__init__()
        self.qkv_dim = qkv_dim
        self.num_heads = heads
        self.pad_idx = pad_idx
        self.learning_rate = learning_rate
        self.weight_decay = weight_decay
        self.pct_start = pct_start
        self.token_embedding = nn.Embedding(vocab, dim, padding_idx=pad_idx)
        self.position_embedding = nn.Embedding(max_pos, dim)
        self.dropout = nn.Dropout(dropout)
        activation_layer = nn.ReLU() if activation == "relu" else nn.GELU()
        self.layers = nn.ModuleList([
            nn.ModuleDict({
                "query": nn.Linear(dim, qkv_dim * heads),
                "key": nn.Linear(dim, qkv_dim * heads),
                "value": nn.Linear(dim, qkv_dim * heads),
                "attention_out": nn.Linear(qkv_dim * heads, dim),
                "norm1": nn.LayerNorm(dim),
                "norm2": nn.LayerNorm(dim),
                "ffn": nn.Sequential(nn.Linear(dim, dim * ffn_multiplier), activation_layer, nn.Linear(dim * ffn_multiplier, dim)),
            })
            for _ in range(num_layers)
        ])
        self.output_head = nn.Linear(dim, vocab, bias=False)
        self.output_head.weight = self.token_embedding.weight
        self.loss_fn = nn.CrossEntropyLoss(ignore_index=pad_idx, label_smoothing=label_smoothing)

    def setup(self, stage=None):
        self.output_head.weight = self.token_embedding.weight
