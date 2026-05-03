from pathlib import Path

import torch
from torch.utils.data import DataLoader, TensorDataset


CORPUS_DIR = Path("data") / "corpus"
SEQUENCE_LENGTH = 256
BATCH_SIZE = 32


def load_merge_rules(path):
    rules = {}
    with open(path, "r", encoding="utf-8") as file:
        for index, line in enumerate(file):
            first, second = line.split()
            rules[(first, second)] = index
    return rules


def load_vocab(path):
    with open(path, "r", encoding="utf-8") as file:
        vocab = [line.strip() for line in file if line.strip()]
    token_to_id = {token: index for index, token in enumerate(vocab)}
    id_to_token = {index: token for token, index in token_to_id.items()}
    return vocab, token_to_id, id_to_token


merge_rules = load_merge_rules(CORPUS_DIR / "MergeRules.txt")
vocab, token2id, id2token = load_vocab(CORPUS_DIR / "Vocab.txt")


def tokens_to_ids(pieces):
    unknown_id = token2id["unk"]
    return [token2id.get(piece, unknown_id) for piece in pieces]


def bpe_encode(word, rules):
    pieces = list(word) + ["</w>"]

    while len(pieces) > 1:
        pairs = {(pieces[index], pieces[index + 1]) for index in range(len(pieces) - 1)}
        best_pair = min(pairs, key=lambda pair: rules.get(pair, float("inf")))

        if best_pair not in rules:
            break

        merged_pieces = []
        index = 0
        first, second = best_pair

        while index < len(pieces):
            if index < len(pieces) - 1 and pieces[index] == first and pieces[index + 1] == second:
                merged_pieces.append(first + second)
                index += 2
            else:
                merged_pieces.append(pieces[index])
                index += 1

        pieces = merged_pieces

    return pieces


def detokenise(token_ids):
    words = []
    buffer = ""

    for token_id in token_ids:
        piece = id2token[int(token_id)]

        if piece == "</w>":
            if buffer:
                words.append(buffer)
                buffer = ""
        elif piece in ("<bos>", "<eos>", "<pad>"):
            continue
        elif piece == "unk":
            buffer += "[UNK]"
        else:
            buffer += piece

    if buffer:
        words.append(buffer)

    return " ".join(words)


def encode_text_file(path):
    ids = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            ids.append(token2id["<bos>"])
            for word in line.split():
                ids.extend(tokens_to_ids(bpe_encode(word.lower(), merge_rules)))
            ids.append(token2id["<eos>"])

    return ids


def save_encoded_text(input_path, output_path):
    token_stream = encode_text_file(input_path)
    tensor = torch.tensor(token_stream, dtype=torch.long)
    torch.save(tensor, output_path)
    return token_stream


def create_language_model_windows(token_stream, sequence_length=SEQUENCE_LENGTH):
    inputs = []
    targets = []
    window_size = sequence_length + 1
    pad_id = token2id["<pad>"]

    for start in range(0, len(token_stream) - window_size, sequence_length):
        window = token_stream[start:start + window_size]
        if window.count(pad_id) / window_size > 0.2:
            continue

        inputs.append(window[:-1])
        targets.append(window[1:])

    input_tensor = torch.tensor(inputs, dtype=torch.long)
    target_tensor = torch.tensor(targets, dtype=torch.long)
    return TensorDataset(input_tensor, target_tensor)


train_ids_stream = save_encoded_text(
    CORPUS_DIR / "Final_Train_Text.txt",
    "train_texttokens.pt",
)
val_ids_stream = save_encoded_text(
    CORPUS_DIR / "Final_Val_Text.txt",
    "val_texttokens.pt",
)

train_data = create_language_model_windows(train_ids_stream)
val_data = create_language_model_windows(val_ids_stream)

train_dataset = DataLoader(
    train_data,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=4,
    pin_memory=True,
    persistent_workers=True,
)
val_dataset = DataLoader(
    val_data,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=4,
    pin_memory=True,
    persistent_workers=True,
)


def encode_prompt(prompt):
    ids = [token2id["<bos>"]]
    for word in prompt.split():
        ids.extend(tokens_to_ids(bpe_encode(word.lower(), merge_rules)))
    return torch.tensor(ids, dtype=torch.long)
