import numpy as np
import tensorflow as tf
import cv2
import matplotlib.pyplot as plt
import pandas as pd
import os, logging
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.applications import ResNet50, ResNet101, EfficientNetB0, VGG16
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,roc_auc_score, classification_report
import seaborn as sns

images_path = '../data/RealWaste'
image_direct = ['1-Cardboard','2-Food Organics','3-Glass','4-Metal','5-Miscellaneous Trash','6-Paper','7-Plastic','8-Textile Trash','9-Vegetation']

x_train = []
y_train = []
x_test = []
y_test = []

for image_type in image_direct:
    full_arrray = []
    i=1
    image_found = True
    while image_found:
        current_path = images_path + '/' + image_type + '/' +str(image_type[2:]) + '_' + str(i) + '.jpg'


        try:
            current_image = cv2.imread(current_path)
            # to rgb 
            image = cv2.cvtColor(current_image,cv2.COLOR_BGR2RGB)

            resize_image = cv2.resize(image, (220,220),interpolation = cv2.INTER_AREA)
            # if i ==1:
            #     print(image)

            full_arrray.append(resize_image)
            i= i+1
        except:
            image_found=False

    train_size = int(0.8*(len(full_arrray)))
    # 80 percent data
    for i in full_arrray[:train_size]:
        x_train.append(i)
        y_train.append(image_type[2:])
    # rest of the 20 percent
    for j in full_arrray[train_size:]:
        x_test.append(j)
        y_test.append(image_type[2:])

# converting to np array

x_train = np.stack(x_train) 
x_test = np.stack(x_test)

# converting the clases to onhot encoding

label_codes = {'Cardboard' : 0,
 'Food Organics' : 1,
 'Glass' : 2,
 'Metal' : 3,
 'Miscellaneous Trash' : 4,
 'Paper' : 5,
 'Plastic' : 6,
 'Textile Trash' : 7,
 'Vegetation' : 8}

y_train = [label_codes[i] for i in y_train]
y_test = [label_codes[i] for i in y_test]

y_train = to_categorical(y_train)
y_test = to_categorical(y_test)

print('Train images shape is ', x_train.shape)
print('Test images shape is ', x_test.shape)
print()
print('Train images labels shape ', y_train.shape)
print('Test images labels size ', y_test.shape)
