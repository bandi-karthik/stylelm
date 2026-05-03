import torch
import torch.nn as nn
import torchvision
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader, SubsetRandomSampler
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split

trans = transforms.Compose([
                           transforms.RandomHorizontalFlip(0.1),
                           transforms.RandomAutocontrast(0.2),
                           transforms.Resize(255),
                           transforms.RandomCrop(200),
                           transforms.ToTensor()])

images = datasets.ImageFolder('E:/pytorch/Scrap_Classification/data/RealWaste',transform=trans)

total_images = np.arange(len(images))

train_idx , test_idx = train_test_split(total_images, test_size=0.2, stratify=images.targets, random_state=42)

train_data = DataLoader(images, batch_size=32, sampler=SubsetRandomSampler(train_idx),num_workers=2)

val_data = DataLoader(images, batch_size=32, sampler=SubsetRandomSampler(test_idx),num_workers=2)

model = models.resnet101(weights=models.ResNet101_Weights.IMAGENET1K_V2)

for par in model.parameters():
    par.requires_grad = False 

input_shape = model.fc.in_features
print('input shape is ', input_shape)

# model.fc = nn.Sequential(nn.Linear(in_features=2048,out_features=500),
#                          nn.BatchNorm2d(500),
#                          nn.ReLU(),
#                          nn.Linear(in_features=500,out_features=256),
#                          nn.MaxPool1d(2),
#                          #nn.BatchNorm1d(128),
#                          nn.Dropout(0.2),
#                          nn.Linear(128,9))

model.fc = nn.Sequential(nn.Linear(in_features=2048,out_features=500),
                         nn.ReLU(),
                         nn.Linear(in_features=500,out_features=256),
                         nn.MaxPool1d(2),
                         nn.BatchNorm1d(128),
                         nn.Dropout(0.2),
                         nn.Linear(128,9))

model = model.cuda()
