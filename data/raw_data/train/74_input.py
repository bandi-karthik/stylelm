import math

import lightning.pytorch as pl
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.optim.lr_scheduler import OneCycleLR


class MLLM(pl.LightningModule):
    def __init__(
        self,
        vocab,
        dim,
        pad_idx,
        max_pos,
        QKV_dim,
        heads,
        num_layers,
        dropout_percentage,
        learning_rate,
        wd,
        ls,
        pct_start,
        act,
        ffn_internal,
    ):
        super().__init__()
        self.save_hyperparameters()

        self.QKV_dim = QKV_dim
        self.head = heads
        self.pad_idx = pad_idx
        self.learning_rate = learning_rate
        self.wd = wd
        self.pct_start = pct_start

        activation = nn.ReLU() if act == "relu" else nn.GELU()

        self.embedtoken = nn.Embedding(vocab, dim, padding_idx=pad_idx)
        self.embedpos = nn.Embedding(max_pos, dim)
        self.dropout = nn.Dropout(dropout_percentage)

        self.layers = nn.ModuleList(
            [
                nn.ModuleDict(
                    {
                        "Q": nn.Linear(dim, QKV_dim * heads),
                        "K": nn.Linear(dim, QKV_dim * heads),
                        "V": nn.Linear(dim, QKV_dim * heads),
                        "headout": nn.Linear(QKV_dim * heads, dim),
                        "norm1": nn.LayerNorm(dim),
                        "norm2": nn.LayerNorm(dim),
                        "FFN": nn.Sequential(
                            nn.Linear(dim, dim * ffn_internal),
                            activation,
                            nn.Linear(dim * ffn_internal, dim),
                        ),
                    }
                )
                for _ in range(num_layers)
            ]
        )

        self.model_head = nn.Linear(dim, vocab, bias=False)
        self.model_head.weight = self.embedtoken.weight
        self.loss = nn.CrossEntropyLoss(ignore_index=pad_idx, label_smoothing=ls)

    def setup(self, stage=None):
        self.model_head.weight = self.embedtoken.weight

    def build_attention_mask(self, input_ids):
        batch_size, seq_len = input_ids.size()
        causal_mask = torch.tril(
            torch.ones(seq_len, seq_len, device=input_ids.device, dtype=torch.bool)
        )
        padding_mask = (input_ids != self.pad_idx).unsqueeze(1).unsqueeze(2)
        return padding_mask & causal_mask

    def split_heads(self, tensor, batch_size, seq_len):
        return tensor.view(batch_size, seq_len, self.head, self.QKV_dim).transpose(1, 2)

    def transformer_block(self, hidden_states, layer, mask):
        batch_size, seq_len, _ = hidden_states.size()

        normalized = layer["norm1"](hidden_states)
        queries = self.split_heads(layer["Q"](normalized), batch_size, seq_len)
        keys = self.split_heads(layer["K"](normalized), batch_size, seq_len)
        values = self.split_heads(layer["V"](normalized), batch_size, seq_len)

        scores = torch.matmul(queries, keys.transpose(-2, -1)) / math.sqrt(self.QKV_dim)
        scores = scores.masked_fill(~mask, float("-inf"))

        attention_weights = F.softmax(scores, dim=-1)
        attention_output = torch.matmul(attention_weights, values)
        attention_output = self.dropout(attention_output)

        attention_output = (
            attention_output.transpose(1, 2)
            .contiguous()
            .view(batch_size, seq_len, self.head * self.QKV_dim)
        )

        hidden_states = hidden_states + self.dropout(layer["headout"](attention_output))

        normalized = layer["norm2"](hidden_states)
        feed_forward_output = self.dropout(layer["FFN"](normalized))
        hidden_states = hidden_states + feed_forward_output

        return hidden_states

    def forward(self, input):
        batch_size, seq_len = input.size()

        token_embeddings = self.embedtoken(input)
        positions = torch.arange(seq_len, device=input.device).unsqueeze(0).expand(batch_size, seq_len)
        position_embeddings = self.embedpos(positions)

        hidden_states = token_embeddings + position_embeddings
        mask = self.build_attention_mask(input)

        for layer in self.layers:
            hidden_states = self.transformer_block(hidden_states, layer, mask)

        return self.model_head(hidden_states)

    def training_step(self, batch, batch_idx):
        x_train, y_train = batch
        logits = self(x_train)
        loss = self.loss(logits.permute(0, 2, 1), y_train)
        self.log("Train_Loss", loss, prog_bar=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x_val, y_val = batch
        logits = self(x_val)
        loss = self.loss(logits.permute(0, 2, 1), y_val)
        self.log("Val_Loss", loss, prog_bar=True)
        return loss

    def configure_optimizers(self):
        optimizer = torch.optim.AdamW(
            self.parameters(),
            lr=self.learning_rate,
            betas=(0.9, 0.99),
            weight_decay=self.wd,
        )

        scheduler = OneCycleLR(
            optimizer,
            max_lr=self.learning_rate,
            total_steps=self.trainer.estimated_stepping_batches,
            pct_start=self.pct_start,
            div_factor=25,
            final_div_factor=10,
        )

        return [optimizer], [{"scheduler": scheduler, "interval": "step", "frequency": 1}]

    def on_train_batch_end(self, *_):
        current_lr = self.trainer.optimizers[0].param_groups[0]["lr"]
        self.log("lr", current_lr, prog_bar=True, logger=False)
