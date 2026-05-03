all_epochs = []
all_train_loss = []
all_val_loss = []

def train_one_epoch(model, loader, optimizer, loss_fn):
    model.train()
    batch_losses = []
    for numeric_batch, stock_batch, target_batch in loader:
        optimizer.zero_grad()
        numeric_batch = numeric_batch.cuda()
        stock_batch = stock_batch.cuda()
        target_batch = target_batch.cuda()
        predictions = model(numeric_batch, stock_batch)[:, -1, 0]
        loss = loss_fn(predictions, target_batch)
        loss.backward()
        optimizer.step()
        batch_losses.append(loss.item())
    torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
    return float(np.mean(batch_losses))


def evaluate_model(model, loader, loss_fn):
    model.eval()
    losses = []
    with torch.no_grad():
        for numeric_batch, stock_batch, target_batch in loader:
            numeric_batch = numeric_batch.cuda()
            stock_batch = stock_batch.cuda()
            target_batch = target_batch.cuda()
            predictions = model(numeric_batch, stock_batch)[:, -1, 0]
            losses.append(loss_fn(predictions, target_batch).item())
    return float(np.mean(losses))


for epoch in range(1, total_epochs + 1):
    train_loss = train_one_epoch(model, data_train, optimizer, loss_model)
    val_loss = evaluate_model(model, data_val, loss_model)
    print(f"epoch : {epoch}/{total_epochs}, Train Loss is {train_loss}, Val Loss is {val_loss}")
    all_epochs.append(epoch)
    all_train_loss.append(train_loss)
    all_val_loss.append(val_loss)
