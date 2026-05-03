def encode_text_file(path, token_to_id, merge_rules):
    token_stream = []
    with open(path, "r", encoding="utf-8") as file_obj:
        for line in file_obj:
            token_stream.append(token_to_id["<bos>"])
            for word in line.split():
                pieces = bpe_encode(word.lower(), merge_rules)
                token_stream.extend(tokens_to_ids(pieces, token_to_id))
            token_stream.append(token_to_id["<eos>"])
    return token_stream


def save_token_tensor(token_ids, output_path):
    tensor = torch.tensor(token_ids, dtype=torch.long)
    torch.save(tensor, output_path)
    return tensor


train_ids_stream = encode_text_file("data/corpus/Final_Train_Text.txt", token2id, merge_rules)
train_ids_tensor = save_token_tensor(train_ids_stream, "train_texttokens.pt")

val_ids_stream = encode_text_file("data/corpus/Final_Val_Text.txt", token2id, merge_rules)
val_ids_tensor = save_token_tensor(val_ids_stream, "val_texttokens.pt")


def make_language_model_windows(token_stream, context_length=256, pad_threshold=0.2):
    inputs, targets = [], []
    pad_id = token2id["<pad>"]
    window_size = context_length + 1
    for start in range(0, len(token_stream) - window_size, context_length):
        window = token_stream[start:start + window_size]
        if window.count(pad_id) / window_size > pad_threshold:
            continue
        inputs.append(window[:-1])
        targets.append(window[1:])
    return inputs, targets
