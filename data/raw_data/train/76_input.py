import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, SubsetRandomSampler
from torchvision import datasets, models, transforms


DATA_DIR = "E:/pytorch/Scrap_Classification/data/RealWaste"
BATCH_SIZE = 32
NUM_CLASSES = 9
EPOCHS = 5


def build_transforms():
    return transforms.Compose(
        [
            transforms.RandomHorizontalFlip(0.1),
            transforms.RandomAutocontrast(0.2),
            transforms.Resize(255),
            transforms.RandomCrop(200),
            transforms.ToTensor(),
        ]
    )


def build_dataloaders(data_dir):
    dataset = datasets.ImageFolder(data_dir, transform=build_transforms())
    indices = np.arange(len(dataset))

    train_idx, validation_idx = train_test_split(
        indices,
        test_size=0.2,
        stratify=dataset.targets,
        random_state=42,
    )

    train_loader = DataLoader(
        dataset,
        batch_size=BATCH_SIZE,
        sampler=SubsetRandomSampler(train_idx),
        num_workers=2,
    )
    validation_loader = DataLoader(
        dataset,
        batch_size=BATCH_SIZE,
        sampler=SubsetRandomSampler(validation_idx),
        num_workers=2,
    )

    return train_loader, validation_loader


def build_model(num_classes):
    model = models.resnet101(weights=models.ResNet101_Weights.IMAGENET1K_V2)

    for parameter in model.parameters():
        parameter.requires_grad = False

    input_features = model.fc.in_features
    print("input shape is ", input_features)

    model.fc = nn.Sequential(
        nn.Linear(input_features, 500),
        nn.ReLU(),
        nn.Linear(500, 256),
        nn.MaxPool1d(2),
        nn.BatchNorm1d(128),
        nn.Dropout(0.2),
        nn.Linear(128, num_classes),
    )

    return model


def train_one_epoch(model, loader, optimizer, loss_fn, device):
    model.train()
    current_loss = []
    correct = 0
    total = 0

    for images, labels in loader:
        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()
        predictions = model(images)
        loss = loss_fn(predictions, labels)
        loss.backward()

        nn.utils.clip_grad_norm_(model.parameters(), max_norm=1)
        optimizer.step()

        correct += (predictions.argmax(1) == labels).sum().item()
        total += images.shape[0]
        current_loss.append(loss.item())

    return np.mean(current_loss), correct / total


def validate(model, loader, loss_fn, device):
    model.eval()
    validation_loss = []
    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in loader:
            images = images.to(device)
            labels = labels.to(device)

            predictions = model(images)
            correct += (predictions.argmax(1) == labels).sum().item()
            total += images.shape[0]
            validation_loss.append(loss_fn(predictions, labels).item())

    return np.mean(validation_loss), correct / total


def plot_losses(train_losses, validation_losses):
    plt.plot(np.arange(1, len(train_losses) + 1), train_losses, label="train_loss")
    plt.plot(np.arange(1, len(validation_losses) + 1), validation_losses, label="val_loss")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    train_data, val_data = build_dataloaders(DATA_DIR)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = build_model(NUM_CLASSES).to(device)

    optimizer = torch.optim.Adam(model.fc.parameters(), lr=0.1)
    step_lr = torch.optim.lr_scheduler.StepLR(optimizer, gamma=0.9, step_size=1)
    loss_fn = nn.CrossEntropyLoss()

    train_losses = []
    validation_losses = []

    for epoch in range(EPOCHS):
        train_loss, train_accuracy = train_one_epoch(model, train_data, optimizer, loss_fn, device)
        validation_loss, validation_accuracy = validate(model, val_data, loss_fn, device)

        train_losses.append(train_loss)
        validation_losses.append(validation_loss)

        print(f"epoch {epoch + 1}/{EPOCHS}, accuracy is {train_accuracy}, Loss is {train_loss}")
        print(f"Val Loss is {validation_loss}, Val Accuracy is {validation_accuracy}")
        step_lr.step()

    plot_losses(train_losses, validation_losses)
