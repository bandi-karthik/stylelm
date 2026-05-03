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
