import torch
import torch.nn as nn
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader, SubsetRandomSampler
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split


def build_image_transforms():
    return transforms.Compose([
        transforms.RandomHorizontalFlip(p=0.1),
        transforms.RandomAutocontrast(p=0.2),
        transforms.Resize(255),
        transforms.RandomCrop(200),
        transforms.ToTensor(),
    ])


def create_data_loaders(data_path, transform, batch_size=32, validation_size=0.2):
    dataset = datasets.ImageFolder(data_path, transform=transform)
    indexes = np.arange(len(dataset))
    train_indexes, validation_indexes = train_test_split(
        indexes,
        test_size=validation_size,
        stratify=dataset.targets,
        random_state=42,
    )
    train_loader = DataLoader(dataset, batch_size=batch_size, sampler=SubsetRandomSampler(train_indexes), num_workers=2)
    validation_loader = DataLoader(dataset, batch_size=batch_size, sampler=SubsetRandomSampler(validation_indexes), num_workers=2)
    return train_loader, validation_loader


def build_resnet_classifier(num_classes=9):
    model = models.resnet101(weights=models.ResNet101_Weights.IMAGENET1K_V2)
    for parameter in model.parameters():
        parameter.requires_grad = False

    print('input shape is ', model.fc.in_features)
    model.fc = nn.Sequential(
        nn.Linear(in_features=2048, out_features=500),
        nn.ReLU(),
        nn.Linear(in_features=500, out_features=256),
        nn.MaxPool1d(2),
        nn.BatchNorm1d(128),
        nn.Dropout(0.2),
        nn.Linear(128, num_classes),
    )
    return model.cuda()


transform = build_image_transforms()
train_data, val_data = create_data_loaders('E:/pytorch/Scrap_Classification/data/RealWaste', transform)
model = build_resnet_classifier()
