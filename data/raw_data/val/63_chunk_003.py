class stock(nn.Module):
    def __init__(self,inp, hidden, out=50):
        super().__init__()
        self.embed = nn.Embedding(num_embeddings=total_stocks,embedding_dim=5)

        self.initial =  nn.Linear(inp+5,32)

        self.seq    =     nn.Sequential(nn.Conv1d(in_channels=32, out_channels=out, kernel_size=3, padding=1),
                                        nn.ReLU(),
                                        nn.Dropout(0.3))
        
        self.norm = nn.LayerNorm(out)
        
        self.lstm = nn.LSTM(out,hidden,num_layers=1,bidirectional=False,batch_first=True)
        self.out = nn.Linear(hidden,1)

    def forward(self, x_num, x_cat):

        x = self.embed(x_cat)

        x = torch.cat([x_num,x],dim=-1)

    
        x = self.initial(x)
        x= x.permute(0,2,1)
        x = self.seq(x)

        x = x.permute(0,2,1)
        x = self.norm(x)
        x, hidden = self.lstm(x)
        x = self.out(x)

        return x
    

    

model = stock(x_train_num.shape[2], 64)

model= model.cuda()

total_epochs = 100
patience = 10
best_val_mape = float('inf')
patience_counter = 0

optimizer = torch.optim.AdamW(model.parameters(), lr=0.0007950684276944156, weight_decay=1.3786320894325623e-05)

scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer,mode='min',factor=0.5997298829503268,patience=1)

def loss_model(y_pred, y_true, epsilon=1e-8):
    denominator = (torch.abs(y_true) + torch.abs(y_pred)) / 2.0
    return torch.mean(torch.abs(y_true - y_pred) / (denominator + epsilon)) * 100
