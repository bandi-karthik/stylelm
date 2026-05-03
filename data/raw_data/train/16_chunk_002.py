optimizer = torch.optim.Adam(model.fc.parameters(), lr=0.1)

step_lr = torch.optim.lr_scheduler.StepLR(optimizer,gamma=0.9, step_size=1) # reduces the lr for each epoch 
lambda_lr = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda=lambda epoch : (epoch+1)-0.1 ) # custome for lr modification

pleatue_lr = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', patience=2, factor=0.1) # for conseucutive epcohs if there is no change in the loss or accuray.

loss = nn.CrossEntropyLoss()

train_final_loss = []
val_final_loss = []

for epoch in range(5):
    model.train()
    current_loss = []
    correct = 0
    total = 0

    val_loss = []
    val_correct = 0
    val_total = 0

    for x_train,y_train in train_data:
        
        #print(x_train)
        x_train = x_train.cuda()
        y_train = y_train.cuda()
        optimizer.zero_grad()

        y_train_pred = model(x_train)

        L = loss(y_train_pred,y_train)

        L.backward()

        nn.utils.clip_grad_norm_(model.parameters(),max_norm=1) # making sure the gradients will not explode 

        optimizer.step()

        correct = correct + (y_train_pred.argmax(1) == y_train).sum().item()
        total +=  x_train.shape[0]

        current_loss.append(L.item())

    model.eval()
    with torch.no_grad():
        for x_test, y_test in val_data:
            x_test = x_test.cuda()
            y_test = y_test.cuda()

            y_test_pred = model(x_test)

            val_correct = val_correct + (y_test_pred.argmax(1) == y_test).sum().item()
            val_total +=  x_test.shape[0]

            val_loss.append(loss(y_test_pred,y_test).item())
    model.train()

    train_final_loss.append(np.mean(current_loss))
    val_final_loss.append(np.mean(val_loss))

    
    print(f'epoch {epoch+1}/5, accuracy is {correct/total}, Loss is {np.mean(current_loss)}')
    print(f'Val Loss is {np.mean(val_loss)}, Val Accuracy is {val_correct/val_total}')
    step_lr.step()
    # lambda_lr.step()
    # pleatue_lr.step()

plt.plot(np.arange(1,6),train_final_loss,label='train_loss')
plt.plot(np.arange(1,6),val_final_loss,label='val_loss')
plt.legend()
plt.show()
