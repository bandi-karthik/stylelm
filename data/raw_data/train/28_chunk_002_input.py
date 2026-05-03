def build_pretrained_base(model_name):
    model_builders = {
        'ResNet50': ResNet50,
        'ResNet101': ResNet101,
        'EfficientNetB0': EfficientNetB0,
        'VGG16': VGG16,
    }
    base_model = model_builders[model_name](weights='imagenet', include_top=False, input_shape=(220, 220, 3))
    base_model.trainable = False
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
    tf.get_logger().setLevel(logging.ERROR)
    return base_model


def build_data_augmentation():
    return keras.models.Sequential([
        keras.Input(shape=(220, 220, 3)),
        keras.layers.RandomCrop(170, 170),
        keras.layers.RandomZoom(height_factor=(-0.2, 0.2), width_factor=(-0.2, 0.2)),
        keras.layers.RandomRotation(factor=0.3, fill_mode='nearest'),
        keras.layers.RandomFlip(mode='horizontal'),
        keras.layers.RandomContrast(factor=0.2),
        keras.layers.RandomTranslation(height_factor=0.2, width_factor=0.2, fill_mode='nearest'),
        keras.layers.RandomFlip(mode='vertical'),
        keras.layers.Resizing(220, 220),
    ])


def make_training_dataset(images, labels, augmentation_layer, batch_size=10):
    return (tf.data.Dataset.from_tensor_slices((images, labels))
            .shuffle(len(images))
            .batch(batch_size)
            .map(lambda x, y: (augmentation_layer(x, training=True), y), num_parallel_calls=tf.data.AUTOTUNE)
            .prefetch(tf.data.AUTOTUNE))


def transfer_learning(pretrained_model=None, epoch=None, validation=None):
    model = keras.Sequential([
        build_pretrained_base(pretrained_model),
        keras.layers.Flatten(),
        keras.layers.Dense(32, activation='relu', kernel_regularizer=keras.regularizers.l2(0.001)),
        keras.layers.BatchNormalization(),
        keras.layers.Dropout(rate=0.2),
        keras.layers.Dense(9, activation='softmax'),
    ])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    augmentation = build_data_augmentation()

    if not validation:
        train_data = make_training_dataset(x_train, y_train, augmentation)
        model.fit(train_data, epochs=epoch)
        return model

    x_t, x_val, y_t, y_val = train_test_split(x_train, y_train, test_size=0.2, stratify=y_train, random_state=42)
    train_val = make_training_dataset(x_t, y_t, augmentation)
    early_stopping = keras.callbacks.EarlyStopping(monitor='val_loss', patience=10, verbose=1, restore_best_weights=True)
    history = model.fit(train_val, epochs=epoch, validation_data=(x_val, y_val), callbacks=[early_stopping])
    return model, history, x_val, y_val
