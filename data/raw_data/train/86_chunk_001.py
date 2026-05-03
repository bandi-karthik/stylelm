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

def transfer_model(model):
    if model == 'ResNet50':
        base = ResNet50(weights='imagenet',include_top=False,input_shape=(220,220,3))
        base.trainable = False
    if model == 'ResNet101':
        base = ResNet101(weights='imagenet',include_top=False,input_shape=(220,220,3))
        base.trainable = False
    if model == 'EfficientNetB0':
        base = EfficientNetB0(weights='imagenet',include_top=False,input_shape=(220,220,3))
        base.trainable = False
    if model == 'VGG16':
        base = VGG16(weights='imagenet',include_top=False,input_shape=(220,220,3))
        base.trainable = False

    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
    tf.get_logger().setLevel(logging.ERROR)
    return base

def data_aug():

    aug_dat =  keras.models.Sequential(
        [
        keras.Input(shape=(220,220,3)),
        keras.layers.RandomCrop(170,170),
        keras.layers.RandomZoom(height_factor=(-0.2,0.2),width_factor=(-0.2,0.2)),
        keras.layers.RandomRotation(factor=0.3,fill_mode='nearest'), # using nearest pixels 
        keras.layers.RandomFlip(mode='horizontal'),
        keras.layers.RandomContrast(factor=0.2),
        keras.layers.RandomTranslation(height_factor=0.2,width_factor=0.2,fill_mode='nearest'),
        keras.layers.RandomFlip(mode='vertical'),
        keras.layers.Resizing(220,220)
        ])
    
    return aug_dat

def transfer_learning(pretrained_model=None,epoch=None,validation=None):

    model = keras.Sequential([
        transfer_model(pretrained_model), 
        keras.layers.Flatten(),
        keras.layers.Dense(32,activation='relu',kernel_regularizer=keras.regularizers.l2(0.001)), # using l2 reg
        #keras.layers.Dense(32,activation='relu'),
        keras.layers.BatchNormalization(),
        keras.layers.Dropout(rate=0.2),
        keras.layers.Dense(9, activation='softmax') 
        ])

    model.compile(optimizer='adam', loss = 'categorical_crossentropy', metrics = ['accuracy'])

    batch_size=10 # using 10 size batch as it is giving good metrics than 5

    data_augmentation = data_aug()

    train_data = (tf.data.Dataset.from_tensor_slices((x_train, y_train)).shuffle(len(x_train)).batch(batch_size).map(lambda x, y: (data_augmentation(x, training=True), y),num_parallel_calls=tf.data.AUTOTUNE).prefetch(tf.data.AUTOTUNE))


    if not validation:
        model.fit(train_data, epochs=epoch)

        return model

    if validation:
        x_t, x_val,y_t, y_val =  train_test_split(x_train,y_train, test_size=0.2,stratify=y_train,random_state=42)

        train_val = (tf.data.Dataset.from_tensor_slices((x_t, y_t)).shuffle(len(x_t)).batch(batch_size).map(lambda x, y: (data_augmentation(x, training=True), y),
                                                                                                                        num_parallel_calls=tf.data.AUTOTUNE).prefetch(tf.data.AUTOTUNE))

        early = keras.callbacks.EarlyStopping(monitor = 'val_loss',patience=10,verbose=1,restore_best_weights=True)

        values = model.fit(train_val, epochs=epoch,validation_data=(x_val,y_val), callbacks=[early])

        return model,values,x_val,y_val

model_res50 = transfer_learning(pretrained_model='ResNet50',epoch=50)

print('ResNet50 Test data evaluation .......')
print()
model_res50.evaluate(x_test,y_test)

model_res101 = transfer_learning(pretrained_model='ResNet101',epoch=50)

print('ResNet101 Test data evaluation .......')
print()
model_res101.evaluate(x_test,y_test)

model_efnet = transfer_learning(pretrained_model='EfficientNetB0',epoch=50)

print('EfficientNetB0 Test data evaluation .......')
print()
model_efnet.evaluate(x_test,y_test)

model_vgg = transfer_learning(pretrained_model='VGG16',epoch=50)

print('VGG16 Test data evaluation .......')
print()
model_vgg.evaluate(x_test,y_test)

model_res50_val,values_res50,x_val_res50,y_val_res50 = transfer_learning(pretrained_model='ResNet50',epoch=100, validation=True)

train_error = [1-i for i in values_res50.history['accuracy']]
val_error = [1-i for i in values_res50.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('ResNet50 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('ResNet50 Test data evaluation on earlystopage model .......')
print()
model_res50_val.evaluate(x_test,y_test)

model_res101_val,values_res101,x_val_res101,y_val_res101 = transfer_learning(pretrained_model='ResNet101',epoch=100,validation=True)

train_error = [1-i for i in values_res101.history['accuracy']]
val_error = [1-i for i in values_res101.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('ResNet101 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('ResNet101 Test data evaluation on earlystopage model .......')
print()
model_res101_val.evaluate(x_test,y_test)

model_efnet_val,values_efnet,x_val_efnet,y_val_efnet = transfer_learning(pretrained_model='EfficientNetB0',epoch=100,validation=True)

train_error = [1-i for i in values_efnet.history['accuracy']]
val_error = [1-i for i in values_efnet.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('EfficientNetB0 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('EfficientNetB0 Test data evaluation on earlystopage model .......')
print()
model_efnet_val.evaluate(x_test,y_test)

model_vgg_val,values_vgg,x_val_vgg,y_val_vgg = transfer_learning(pretrained_model='VGG16',epoch=100,validation=True)

train_error = [1-i for i in values_vgg.history['accuracy']]
val_error = [1-i for i in values_vgg.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('VGG16 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('VGG16 Test data evaluation on earlystopage model .......')
print()
model_vgg_val.evaluate(x_test,y_test)

all_models = [('ResNet50',model_res50_val),('ResNet101',model_res101_val), ('EfficientNetB0',model_efnet_val),('VGG16',model_vgg_val)]

def metrics(x,y,y_scores):
    print()
    cm = confusion_matrix(x,y)
    sns.heatmap(cm,annot=True,fmt='d')
    plt.show()
    print(classification_report(x,y))
    print()
    auc = roc_auc_score(x,y_scores,multi_class='ovr')
    print('Auc Score is =', auc)

def metrics_input(x,y,all_models):
    for model_name, using_model in all_models:
        print()
        print('--------------------------------------')
        print(f'Getting metrics from {model_name}')
        print('--------------------------------------')
        print()
        y_pred = using_model.predict(x)
        metrics(np.argmax(y,axis=1),np.argmax(y_pred,axis=1),y_pred)

print('All the model Training Data Metrics .......')
print()
metrics_input(x_train,y_train,all_models)

print('All the model Testing Data Metrics .......')
print()
metrics_input(x_test,y_test,all_models)

print('All the model Validation Data Metrics .......')
print()
metrics_input(x_val_res50,y_val_res50,[all_models[0]])
metrics_input(x_val_res101,y_val_res101,[all_models[1]])
metrics_input(x_val_efnet,y_val_efnet,[all_models[2]])
metrics_input(x_val_vgg,y_val_vgg,[all_models[3]])
