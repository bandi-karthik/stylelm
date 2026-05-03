def build_dataloader(inputs, targets, batch_size=32, shuffle=False):
    input_tensor = torch.tensor(inputs, dtype=torch.long)
    target_tensor = torch.tensor(targets, dtype=torch.long)
    dataset = TensorDataset(input_tensor, target_tensor)
    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=shuffle,
        num_workers=4,
        pin_memory=True,
        persistent_workers=True,
    )


train_inputs, train_targets = make_language_model_windows(train_ids_stream)
val_inputs, val_targets = make_language_model_windows(val_ids_stream)
train_dataset = build_dataloader(train_inputs, train_targets, batch_size=32, shuffle=True)
val_dataset = build_dataloader(val_inputs, val_targets, batch_size=32, shuffle=False)


def encode_prompt(prompt):
    token_ids = [token2id["<bos>"]]
    for word in prompt.split():
        token_ids.extend(tokens_to_ids(bpe_encode(word.lower(), merge_rules), token2id))
    return torch.tensor(token_ids, dtype=torch.long)
