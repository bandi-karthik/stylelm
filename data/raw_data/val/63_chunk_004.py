all_epochs = []
all_train_loss = []
all_val_loss = []
all_val_pct = []

for epoch in range(1,total_epochs+1):
    model.train()

    current_loss = []

    for x_num, x_cat, y in data_train:

        # print(x_num.shape)
        # print(x_cat.shape)

        optimizer.zero_grad()
        x_num , x_cat, y = x_num.cuda(), x_cat.cuda(), y.cuda()

        y_pred = model(x_num,x_cat)

        y_pred = y_pred[:,-1,0]

        loss = loss_model(y_pred, y)

        loss.backward()

        optimizer.step()

        current_loss.append(loss.item())

    val_loss = []
    torch.nn.utils.clip_grad_norm_(model.parameters(),max_norm=1.0)
    model.eval()

    with torch.no_grad():
        for x_num_val , x_cat_val, y in data_val:
            x_num_val , x_cat_val, y = x_num_val.cuda() , x_cat_val.cuda(), y.cuda()

            y_val_pred = model(x_num_val, x_cat_val)

            y_val_pred = y_val_pred[:,-1,0]

            L = loss_model(y_val_pred,y)



            val_loss.append(L.item())
   

            
    
    avg_curr_loss = np.mean(current_loss)
    avg_val_loss = np.mean(val_loss)


    #scheduler.step(avg_val_loss)

    if epoch%1 ==0:

        print(f'epoch : {epoch}/{total_epochs}, Train Loss is {avg_curr_loss}, Val Loss is {avg_val_loss}')

        all_epochs.append(epoch)
        all_train_loss.append(avg_curr_loss)
        all_val_loss.append(avg_val_loss)





    # if avg_val_loss < best_val_mape:
    #     best_val_mape = avg_val_loss
    #     patience_counter = 0
    #     torch.save(model.state_dict(), 'best_model.pt')  # save the best‐so‐far
    # else:
    #     patience_counter += 1

    # if patience_counter >= patience:
    #     print(f"\nEarly stopping at epoch {epoch} (no improvement in last {patience} epochs).")
    #     break
