import torch
import torch.nn as nn


class StockPriceModel(nn.Module):
    def __init__(self, num_features, hidden_size, total_stocks, conv_channels=50):
        super().__init__()
        self.stock_embedding = nn.Embedding(num_embeddings=total_stocks, embedding_dim=5)
        self.feature_projection = nn.Linear(num_features + 5, 32)
        self.temporal_encoder = nn.Sequential(
            nn.Conv1d(in_channels=32, out_channels=conv_channels, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Dropout(0.3),
        )
        self.normalization = nn.LayerNorm(conv_channels)
        self.recurrent_layer = nn.LSTM(conv_channels, hidden_size, num_layers=1, batch_first=True)
        self.output_layer = nn.Linear(hidden_size, 1)

    def forward(self, numeric_features, stock_ids):
        embedded_stock = self.stock_embedding(stock_ids)
        combined_features = torch.cat([numeric_features, embedded_stock], dim=-1)
        projected = self.feature_projection(combined_features).permute(0, 2, 1)
        encoded = self.temporal_encoder(projected).permute(0, 2, 1)
        encoded = self.normalization(encoded)
        sequence_output, _ = self.recurrent_layer(encoded)
        return self.output_layer(sequence_output)


def symmetric_mape_loss(predictions, targets, epsilon=1e-8):
    denominator = (torch.abs(targets) + torch.abs(predictions)) / 2.0
    return torch.mean(torch.abs(targets - predictions) / (denominator + epsilon)) * 100


model = StockPriceModel(num_features=x_train_num.shape[2], hidden_size=64, total_stocks=total_stocks).cuda()
optimizer = torch.optim.AdamW(model.parameters(), lr=0.0007950684276944156, weight_decay=1.3786320894325623e-05)
scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode="min", factor=0.5997298829503268, patience=1)
