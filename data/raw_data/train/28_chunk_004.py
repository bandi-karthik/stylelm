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
