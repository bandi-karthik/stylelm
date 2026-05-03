def train_epoch(model, loader, optimizer, criterion):
    model.train()
    losses = []
    correct = 0
    total = 0
    for images, labels in loader:
        images, labels = images.cuda(), labels.cuda()
        optimizer.zero_grad()
        predictions = model(images)
        loss_value = criterion(predictions, labels)
        loss_value.backward()
        nn.utils.clip_grad_norm_(model.parameters(), max_norm=1)
        optimizer.step()
        correct += (predictions.argmax(1) == labels).sum().item()
        total += images.shape[0]
        losses.append(loss_value.item())
    return float(np.mean(losses)), correct / total


def validate_epoch(model, loader, criterion):
    model.eval()
    losses = []
    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in loader:
            images, labels = images.cuda(), labels.cuda()
            predictions = model(images)
            correct += (predictions.argmax(1) == labels).sum().item()
            total += images.shape[0]
            losses.append(criterion(predictions, labels).item())
    model.train()
    return float(np.mean(losses)), correct / total


for epoch in range(5):
    train_loss, train_accuracy = train_epoch(model, train_data, optimizer, loss)
    validation_loss, validation_accuracy = validate_epoch(model, val_data, loss)
    train_final_loss.append(train_loss)
    val_final_loss.append(validation_loss)
    print(f"epoch {epoch + 1}/5, accuracy is {train_accuracy}, Loss is {train_loss}")
    print(f"Val Loss is {validation_loss}, Val Accuracy is {validation_accuracy}")
    step_lr.step()

plt.plot(np.arange(1, 6), train_final_loss, label="train_loss")
plt.plot(np.arange(1, 6), val_final_loss, label="val_loss")
plt.legend()
plt.show()
