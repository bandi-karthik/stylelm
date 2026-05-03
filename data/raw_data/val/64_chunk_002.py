train_ids_stream = []
with open("data\corpus\Final_Train_Text.txt", "r") as f:
    for line in f:
        train_ids_stream.append(token2id["<bos>"])
        for word in line.split():
            pieces = bpe_encode(word.lower(), merge_rules)
            train_ids_stream.extend(tok_id(pieces))
        train_ids_stream.append(token2id["<eos>"])

train_ids_tensor = torch.tensor(train_ids_stream, dtype=torch.long)
torch.save(train_ids_tensor, "train_texttokens.pt")
# print('train tokens saved')


val_ids_stream = []
with open("data\corpus\Final_Val_Text.txt", "r") as f:
    for line in f:
        val_ids_stream.append(token2id["<bos>"])
        for word in line.split():
            pieces = bpe_encode(word.lower(), merge_rules)
            val_ids_stream.extend(tok_id(pieces))
        val_ids_stream.append(token2id["<eos>"])

val_ids_tensor = torch.tensor(val_ids_stream, dtype=torch.long)
torch.save(val_ids_tensor, "val_texttokens.pt")
# print('val tokens saved')

# # Train tokens
# train_ids = torch.load("E:/Projects/Seq2Seq/data/train_texttokens.pt", map_location="cpu")
# train_ids_stream       = train_ids.tolist() 


# # validation set tokens 
# val_ids = torch.load("E:/Projects/Seq2Seq/data/val_texttokens.pt", map_location="cpu")
# val_ids_stream       = val_ids.tolist() 



train_inputs, train_targets = [], []


for i in range(0, len(train_ids_stream) - 257, 256):
    window = train_ids_stream[i : i + 257]
    if window.count(token2id["<pad>"]) / 257 > 0.2: # skipping the window if there are more than 20 percent of the padding tokens in it 
        continue
    train_inputs.append(window[:-1])
    train_targets.append(window[1:])
