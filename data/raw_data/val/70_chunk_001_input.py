import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, SubsetRandomSampler
from torchvision import datasets, models, transforms

DATA_DIR = "E:/pytorch/Scrap_Classification/data/RealWaste"
NUM_CLASSES = 9


def build_image_transforms():
    return transforms.Compose([
        transforms.RandomHorizontalFlip(p=0.1),
        transforms.RandomAutocontrast(p=0.2),
        transforms.Resize(255),
        transforms.RandomCrop(200),
        transforms.ToTensor(),
    ])


def create_dataloaders(data_dir, batch_size=32):
    dataset = datasets.ImageFolder(data_dir, transform=build_image_transforms())
    indices = np.arange(len(dataset))
    train_indices, validation_indices = train_test_split(
        indices,
        test_size=0.2,
        stratify=dataset.targets,
        random_state=42,
    )
    train_loader = DataLoader(dataset, batch_size=batch_size, sampler=SubsetRandomSampler(train_indices), num_workers=2)
    validation_loader = DataLoader(dataset, batch_size=batch_size, sampler=SubsetRandomSampler(validation_indices), num_workers=2)
    return train_loader, validation_loader


def build_resnet_classifier(num_classes):
    model = models.resnet101(weights=models.ResNet101_Weights.IMAGENET1K_V2)
    for parameter in model.parameters():
        parameter.requires_grad = False
    print("input shape is ", model.fc.in_features)
    model.fc = nn.Sequential(
        nn.Linear(model.fc.in_features, 500),
        nn.ReLU(),
        nn.Linear(500, 256),
        nn.MaxPool1d(2),
        nn.BatchNorm1d(128),
        nn.Dropout(0.2),
        nn.Linear(128, num_classes),
    )
    return model.cuda()


train_data, val_data = create_dataloaders(DATA_DIR)
model = build_resnet_classifier(NUM_CLASSES)
optimizer = torch.optim.Adam(model.fc.parameters(), lr=0.1)
step_lr = torch.optim.lr_scheduler.StepLR(optimizer, gamma=0.9, step_size=1)
loss = nn.CrossEntropyLoss()
train_final_loss, val_final_loss = [], []
