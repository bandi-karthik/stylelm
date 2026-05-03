import os
import logging
import cv2
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.applications import ResNet50, ResNet101, EfficientNetB0, VGG16
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, roc_auc_score, classification_report
import seaborn as sns


IMAGE_SIZE = (220, 220)
IMAGE_ROOT = '../data/RealWaste'
CLASS_FOLDERS = [
    '1-Cardboard', '2-Food Organics', '3-Glass', '4-Metal', '5-Miscellaneous Trash',
    '6-Paper', '7-Plastic', '8-Textile Trash', '9-Vegetation',
]
LABEL_CODES = {
    'Cardboard': 0, 'Food Organics': 1, 'Glass': 2, 'Metal': 3, 'Miscellaneous Trash': 4,
    'Paper': 5, 'Plastic': 6, 'Textile Trash': 7, 'Vegetation': 8,
}


def load_realwaste_images(image_root, class_folders, train_fraction=0.8):
    x_train, y_train, x_test, y_test = [], [], [], []
    for class_folder in class_folders:
        class_images = []
        image_index = 1
        while True:
            image_name = f"{class_folder[2:]}_{image_index}.jpg"
            image_path = os.path.join(image_root, class_folder, image_name)
            image = cv2.imread(image_path)
            if image is None:
                break
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            class_images.append(cv2.resize(image, IMAGE_SIZE, interpolation=cv2.INTER_AREA))
            image_index += 1

        split_index = int(train_fraction * len(class_images))
        x_train.extend(class_images[:split_index])
        y_train.extend([class_folder[2:]] * split_index)
        x_test.extend(class_images[split_index:])
        y_test.extend([class_folder[2:]] * (len(class_images) - split_index))

    return np.stack(x_train), np.stack(x_test), y_train, y_test


def encode_labels(labels):
    return to_categorical([LABEL_CODES[label] for label in labels])


x_train, x_test, y_train, y_test = load_realwaste_images(IMAGE_ROOT, CLASS_FOLDERS)
y_train = encode_labels(y_train)
y_test = encode_labels(y_test)
print('Train images shape is ', x_train.shape)
print('Test images shape is ', x_test.shape)
print('Train images labels shape ', y_train.shape)
print('Test images labels size ', y_test.shape)
