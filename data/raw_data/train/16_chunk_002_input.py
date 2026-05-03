def train_one_epoch(model, data_loader, criterion, optimizer):
    model.train()
    batch_losses = []
    correct_predictions = 0
    total_examples = 0

    for images, labels in data_loader:
        images = images.cuda()
        labels = labels.cuda()

        optimizer.zero_grad()
        predictions = model(images)
        loss_value = criterion(predictions, labels)
        loss_value.backward()
        nn.utils.clip_grad_norm_(model.parameters(), max_norm=1)
        optimizer.step()

        correct_predictions += (predictions.argmax(1) == labels).sum().item()
        total_examples += images.shape[0]
        batch_losses.append(loss_value.item())

    return np.mean(batch_losses), correct_predictions / total_examples


def evaluate(model, data_loader, criterion):
    model.eval()
    validation_losses = []
    correct_predictions = 0
    total_examples = 0

    with torch.no_grad():
        for images, labels in data_loader:
            images = images.cuda()
            labels = labels.cuda()
            predictions = model(images)

            correct_predictions += (predictions.argmax(1) == labels).sum().item()
            total_examples += images.shape[0]
            validation_losses.append(criterion(predictions, labels).item())

    return np.mean(validation_losses), correct_predictions / total_examples


optimizer = torch.optim.Adam(model.fc.parameters(), lr=0.1)
scheduler = torch.optim.lr_scheduler.StepLR(optimizer, gamma=0.9, step_size=1)
criterion = nn.CrossEntropyLoss()
train_final_loss = []
val_final_loss = []

for epoch in range(5):
    train_loss, train_accuracy = train_one_epoch(model, train_data, criterion, optimizer)
    validation_loss, validation_accuracy = evaluate(model, val_data, criterion)

    train_final_loss.append(train_loss)
    val_final_loss.append(validation_loss)

    print(f'epoch {epoch + 1}/5, accuracy is {train_accuracy}, Loss is {train_loss}')
    print(f'Val Loss is {validation_loss}, Val Accuracy is {validation_accuracy}')
    scheduler.step()

plt.plot(np.arange(1, 6), train_final_loss, label='train_loss')
plt.plot(np.arange(1, 6), val_final_loss, label='val_loss')
plt.legend()
plt.show()
