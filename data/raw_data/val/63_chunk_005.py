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
