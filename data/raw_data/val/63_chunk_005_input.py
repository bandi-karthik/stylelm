import pytorch_lightning as pl
import torch
import torch.nn as nn


class StockLightningModule(pl.LightningModule):
    def __init__(self, input_size, hidden_size, total_stocks, conv_channels=50, learning_rate=1e-3):
        super().__init__()
        self.save_hyperparameters()
        self.stock_embedding = nn.Embedding(total_stocks, 5)
        self.input_projection = nn.Linear(input_size + 5, 32)
        self.convolution = nn.Sequential(
            nn.Conv1d(32, conv_channels, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Dropout(0.3),
        )
        self.layer_norm = nn.LayerNorm(conv_channels)
        self.lstm = nn.LSTM(conv_channels, hidden_size, batch_first=True)
        self.regressor = nn.Linear(hidden_size, 1)
        self.criterion = nn.MSELoss()

    def forward(self, numeric_inputs, stock_inputs):
        stock_embedding = self.stock_embedding(stock_inputs)
        features = torch.cat([numeric_inputs, stock_embedding], dim=-1)
        features = self.input_projection(features).permute(0, 2, 1)
        features = self.convolution(features).permute(0, 2, 1)
        features = self.layer_norm(features)
        sequence_output, _ = self.lstm(features)
        return self.regressor(sequence_output)

    def training_step(self, batch, batch_idx):
        numeric_inputs, stock_inputs, targets = batch
        predictions = self(numeric_inputs, stock_inputs)
        loss = self.criterion(predictions[:, -1, 0], targets)
        self.log("train_loss", loss, prog_bar=True)
        return loss

    def validation_step(self, batch, batch_idx):
        numeric_inputs, stock_inputs, targets = batch
        predictions = self(numeric_inputs, stock_inputs)
        loss = self.criterion(predictions[:, -1, 0], targets)
        self.log("val_loss", loss, prog_bar=True)
        return loss

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=self.hparams.learning_rate)


lightning_model = StockLightningModule(INPUT_SIZE, HIDDEN_SIZE, TOTAL_STOCKS, learning_rate=1e-3)
trainer = pl.Trainer(max_epochs=10, accelerator="auto")
trainer.fit(lightning_model, data_train, data_val)
