val_inputs, val_targets = [], []

for i in range(0, len(val_ids_stream) - 257, 256):
    window = val_ids_stream[i : i + 257]
    if window.count(token2id["<pad>"]) / 257 > 0.2:
        continue
    val_inputs.append(window[:-1])
    val_targets.append(window[1:])

inputs_tensor_train  = torch.tensor(train_inputs,  dtype=torch.long)
targets_tensor_train = torch.tensor(train_targets, dtype=torch.long)

inputs_tensor_val  = torch.tensor(val_inputs,  dtype=torch.long)
targets_tensor_val = torch.tensor(val_targets, dtype=torch.long)

train_data   = TensorDataset(inputs_tensor_train, targets_tensor_train)
val_data = TensorDataset(inputs_tensor_val, targets_tensor_val)


train_dataset = DataLoader(train_data, batch_size=32, shuffle=True,  num_workers=4,pin_memory=True, persistent_workers=True)
val_dataset = DataLoader(val_data,   batch_size=32, shuffle=False, num_workers=4,pin_memory=True, persistent_workers=True)


def encode_prompt(prompt: str):
    ids = [token2id["<bos>"]]
    for word in prompt.split():
        ids.extend(tok_id(bpe_encode(word.lower(), merge_rules)))
    return torch.tensor(ids, dtype=torch.long)
