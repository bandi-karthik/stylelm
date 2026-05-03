import torch 
import torch.nn as nn 
from torchvision import transforms as tf
from torchvision import datasets
from  torch.utils.data import DataLoader
import matplotlib.pyplot as plt
import cv2
import  numpy as np

trnsf = tf.Compose([tf.Resize((500,500)),tf.RandomRotation(30),
                          tf.RandomCrop(450),
                          tf.RandomVerticalFlip(0.3),
                          tf.RandomHorizontalFlip(0.3),
                          tf.ToTensor()])

images = datasets.ImageFolder('E:/Projects/shop/data/train_images/',transform=trnsf)

data = DataLoader(images,batch_size=len(images),shuffle=False)

name = 0
for img_batch, cls_batch in data:
    for i in range(len(img_batch)):
        cur_img = img_batch[i]
        cur_img = cur_img.permute(1, 2, 0).numpy() * 255
        cur_img = cur_img.astype(np.uint8)
        cur_img = cv2.cvtColor(cur_img, cv2.COLOR_RGB2BGR)
        cv2.imwrite(f'E:/Projects/shop/data/augmented data/{name}.jpeg', cur_img)
        name += 1
