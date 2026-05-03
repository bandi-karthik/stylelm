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

optimizer = torch.optim.Adam(model.fc.parameters(), lr=0.1)

step_lr = torch.optim.lr_scheduler.StepLR(optimizer,gamma=0.9, step_size=1) # reduces the lr for each epoch 
lambda_lr = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda=lambda epoch : (epoch+1)-0.1 ) # custome for lr modification

pleatue_lr = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', patience=2, factor=0.1) # for conseucutive epcohs if there is no change in the loss or accuray.

loss = nn.CrossEntropyLoss()

train_final_loss = []
val_final_loss = []

for epoch in range(5):
    model.train()
    current_loss = []
    correct = 0
    total = 0

    val_loss = []
    val_correct = 0
    val_total = 0

    for x_train,y_train in train_data:
        
        #print(x_train)
        x_train = x_train.cuda()
        y_train = y_train.cuda()
        optimizer.zero_grad()

        y_train_pred = model(x_train)

        L = loss(y_train_pred,y_train)

        L.backward()

        nn.utils.clip_grad_norm_(model.parameters(),max_norm=1) # making sure the gradients will not explode 

        optimizer.step()

        correct = correct + (y_train_pred.argmax(1) == y_train).sum().item()
        total +=  x_train.shape[0]

        current_loss.append(L.item())

    model.eval()
    with torch.no_grad():
        for x_test, y_test in val_data:
            x_test = x_test.cuda()
            y_test = y_test.cuda()

            y_test_pred = model(x_test)

            val_correct = val_correct + (y_test_pred.argmax(1) == y_test).sum().item()
            val_total +=  x_test.shape[0]

            val_loss.append(loss(y_test_pred,y_test).item())
    model.train()

    train_final_loss.append(np.mean(current_loss))
    val_final_loss.append(np.mean(val_loss))

    
    print(f'epoch {epoch+1}/5, accuracy is {correct/total}, Loss is {np.mean(current_loss)}')
    print(f'Val Loss is {np.mean(val_loss)}, Val Accuracy is {val_correct/val_total}')
    step_lr.step()
    # lambda_lr.step()
    # pleatue_lr.step()

plt.plot(np.arange(1,6),train_final_loss,label='train_loss')
plt.plot(np.arange(1,6),val_final_loss,label='val_loss')
plt.legend()
plt.show()
