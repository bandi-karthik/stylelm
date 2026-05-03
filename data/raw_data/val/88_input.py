import torch
import torch.nn as nn
from torchvision import transforms as tf
from torchvision import datasets
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt
import cv2
import numpy as np
image_transform = tf.Compose([tf.Resize((500, 500)), tf.RandomRotation(30), tf.RandomCrop(450), tf.RandomVerticalFlip(0.3), tf.RandomHorizontalFlip(0.3), tf.ToTensor()])
images = datasets.ImageFolder('E:/Projects/shop/data/train_images/', transform=image_transform)
data = DataLoader(images, batch_size=len(images), shuffle=False)
name = 0
for image_batch, class_batch in data:
    for i in range(len(image_batch)):
        current_image = image_batch[i]
        current_image = current_image.permute(1, 2, 0).numpy() * 255
        current_image = current_image.astype(np.uint8)
        current_image = cv2.cvtColor(current_image, cv2.COLOR_RGB2BGR)
        cv2.imwrite(f'E:/Projects/shop/data/augmented data/{name}.jpeg', current_image)
        name += 1
