import numpy as np
import tensorflow as tf
import cv2
import matplotlib.pyplot as plt
import pandas as pd
import os
import logging
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.applications import ResNet50, ResNet101, EfficientNetB0, VGG16
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, roc_auc_score, classification_report
import seaborn as sns

IMAGES_PATH = '../data/RealWaste'
CATEGORIES = ['1-Cardboard', '2-Food Organics', '3-Glass', '4-Metal',
               '5-Miscellaneous Trash', '6-Paper', '7-Plastic', '8-Textile Trash', '9-Vegetation']
IMAGE_SIZE = (220, 220)
LABEL_MAP = {
    'Cardboard': 0, 'Food Organics': 1, 'Glass': 2, 'Metal': 3,
    'Miscellaneous Trash': 4, 'Paper': 5, 'Plastic': 6,
    'Textile Trash': 7, 'Vegetation': 8
}

def load_images_for_category(category, base_path, image_size):
    label = category[2:]
    images = []
    i = 1
    while True:
        path = os.path.join(base_path, category, f"{label}_{i}.jpg")
        img = cv2.imread(path)
        if img is None:
            break
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, image_size, interpolation=cv2.INTER_AREA)
        images.append(img)
        i += 1
    return images, label

def split_images(images, label, train_ratio=0.8):
    split = int(train_ratio * len(images))
    return images[:split], images[split:], [label] * split, [label] * (len(images) - split)

x_train, y_train, x_test, y_test = [], [], [], []
for category in CATEGORIES:
    images, label = load_images_for_category(category, IMAGES_PATH, IMAGE_SIZE)
    train_imgs, test_imgs, train_labels, test_labels = split_images(images, label)
    x_train.extend(train_imgs)
    y_train.extend(train_labels)
    x_test.extend(test_imgs)
    y_test.extend(test_labels)

x_train = np.stack(x_train)
x_test = np.stack(x_test)
y_train = to_categorical([LABEL_MAP[l] for l in y_train])
y_test = to_categorical([LABEL_MAP[l] for l in y_test])

print('Train images shape is ', x_train.shape)
print('Test images shape is ', x_test.shape)
print('Train images labels shape ', y_train.shape)
print('Test images labels size ', y_test.shape)

def get_pretrained_base(model_name):
    architectures = {
        'ResNet50': ResNet50,
        'ResNet101': ResNet101,
        'EfficientNetB0': EfficientNetB0,
        'VGG16': VGG16
    }
    base = architectures[model_name](weights='imagenet', include_top=False, input_shape=(*IMAGE_SIZE, 3))
    base.trainable = False
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
    tf.get_logger().setLevel(logging.ERROR)
    return base

def build_augmentation_pipeline():
    return keras.models.Sequential([
        keras.Input(shape=(*IMAGE_SIZE, 3)),
        keras.layers.RandomCrop(170, 170),
        keras.layers.RandomZoom(height_factor=(-0.2, 0.2), width_factor=(-0.2, 0.2)),
        keras.layers.RandomRotation(factor=0.3, fill_mode='nearest'),
        keras.layers.RandomFlip(mode='horizontal'),
        keras.layers.RandomContrast(factor=0.2),
        keras.layers.RandomTranslation(height_factor=0.2, width_factor=0.2, fill_mode='nearest'),
        keras.layers.RandomFlip(mode='vertical'),
        keras.layers.Resizing(*IMAGE_SIZE)
    ])

def build_transfer_model(base, num_classes=9):
    return keras.Sequential([
        base,
        keras.layers.Flatten(),
        keras.layers.Dense(32, activation='relu', kernel_regularizer=keras.regularizers.l2(0.001)),
        keras.layers.BatchNormalization(),
        keras.layers.Dropout(rate=0.2),
        keras.layers.Dense(num_classes, activation='softmax')
    ])

def train_transfer_model(model_name, epochs, use_validation=False, batch_size=10):
    base = get_pretrained_base(model_name)
    model = build_transfer_model(base)
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    augmentation = build_augmentation_pipeline()

    def make_dataset(x, y):
        return (tf.data.Dataset.from_tensor_slices((x, y))
                .shuffle(len(x))
                .batch(batch_size)
                .map(lambda xb, yb: (augmentation(xb, training=True), yb),
                     num_parallel_calls=tf.data.AUTOTUNE)
                .prefetch(tf.data.AUTOTUNE))

    if not use_validation:
        model.fit(make_dataset(x_train, y_train), epochs=epochs)
        return model

    x_t, x_val, y_t, y_val = train_test_split(x_train, y_train, test_size=0.2,
                                               stratify=y_train, random_state=42)
    early_stop = keras.callbacks.EarlyStopping(monitor='val_loss', patience=10,
                                               verbose=1, restore_best_weights=True)
    history = model.fit(make_dataset(x_t, y_t), epochs=epochs,
                        validation_data=(x_val, y_val), callbacks=[early_stop])
    return model, history, x_val, y_val

def plot_error_curve(history, model_name):
    train_err = [1 - acc for acc in history.history['accuracy']]
    val_err = [1 - acc for acc in history.history['val_accuracy']]
    epochs = range(1, len(train_err) + 1)
    plt.plot(epochs, train_err, label='Train Error')
    plt.plot(epochs, val_err, label='Validation Error')
    plt.title(f'{model_name} early stoppage plot')
    plt.xlabel('Epochs')
    plt.ylabel('Error')
    plt.legend()
    plt.show()
    print('Validation errors:', val_err)
    print('Training errors:', train_err)
    print('Best Epoch:', epochs[np.argmin(val_err)])

def evaluate_model(model, model_name):
    print(f'{model_name} Test data evaluation .......')
    model.evaluate(x_test, y_test)

# Train without validation
for name in ['ResNet50', 'ResNet101', 'EfficientNetB0', 'VGG16']:
    m = train_transfer_model(name, epochs=50)
    evaluate_model(m, name)

# Train with early stopping and validation
models_val = {}
for name in ['ResNet50', 'ResNet101', 'EfficientNetB0', 'VGG16']:
    model_v, hist, xv, yv = train_transfer_model(name, epochs=100, use_validation=True)
    models_val[name] = (model_v, hist, xv, yv)
    plot_error_curve(hist, name)
    evaluate_model(model_v, f'{name} (early stopping)')

def compute_metrics(y_true, y_pred, y_scores):
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt='d')
    plt.show()
    print(classification_report(y_true, y_pred))
    auc = roc_auc_score(y_true, y_scores, multi_class='ovr')
    print('AUC Score =', auc)

def evaluate_all_models(x, y, model_list):
    for model_name, model in model_list:
        print()
        print(f'--------------------------------------')
        print(f'Getting metrics from {model_name}')
        print(f'--------------------------------------')
        y_pred = model.predict(x)
        compute_metrics(np.argmax(y, axis=1), np.argmax(y_pred, axis=1), y_pred)

all_models = [(name, data[0]) for name, data in models_val.items()]
print('All the model Training Data Metrics .......')
evaluate_all_models(x_train, y_train, all_models)

print('All the model Testing Data Metrics .......')
evaluate_all_models(x_test, y_test, all_models)

print('All the model Validation Data Metrics .......')
for i, (name, (model_v, _, xv, yv)) in enumerate(models_val.items()):
    evaluate_all_models(xv, yv, [(name, model_v)])
