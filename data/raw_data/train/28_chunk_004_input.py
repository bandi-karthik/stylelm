def plot_training_history(history, model_name):
    train_error = [1 - accuracy for accuracy in history.history['accuracy']]
    validation_error = [1 - accuracy for accuracy in history.history['val_accuracy']]
    epochs = range(1, len(train_error) + 1)

    plt.plot(epochs, train_error, label='Train Error')
    plt.plot(epochs, validation_error, label='Validation Error')
    plt.title(f'{model_name} early stopage plot')
    plt.xlabel('Epochs')
    plt.ylabel('Error')
    plt.legend()
    plt.show()

    print('Validation errors are ...............')
    print(validation_error)
    print('Training errors are .................')
    print(train_error)
    print('The Best Epoch is at ', epochs[np.argmin(validation_error)])


def train_with_validation_and_report(model_name):
    model, history, x_val, y_val = transfer_learning(pretrained_model=model_name, epoch=100, validation=True)
    plot_training_history(history, model_name)
    print(f'{model_name} Test data evaluation on earlystopage model .......')
    print()
    model.evaluate(x_test, y_test)
    return model, history, x_val, y_val


model_res50_val, values_res50, x_val_res50, y_val_res50 = train_with_validation_and_report('ResNet50')
model_res101_val, values_res101, x_val_res101, y_val_res101 = train_with_validation_and_report('ResNet101')
