import torch
from pathlib import Path
from torch.utils.data import DataLoader, TensorDataset

CORPUS_DIR = Path("data/corpus")


def load_merge_rules(path):
    with open(path, "r", encoding="utf-8") as file_obj:
        return {tuple(line.split()): rank for rank, line in enumerate(file_obj)}


def load_vocabulary(path):
    with open(path, "r", encoding="utf-8") as file_obj:
        vocab = [token.strip() for token in file_obj]
    token_to_id = {token: idx for idx, token in enumerate(vocab)}
    id_to_token = {idx: token for idx, token in enumerate(vocab)}
    return vocab, token_to_id, id_to_token


def tokens_to_ids(pieces, token_to_id):
    unknown_id = token_to_id["unk"]
    return [token_to_id.get(piece, unknown_id) for piece in pieces]


def bpe_encode(word, merge_rules):
    sequence = list(word) + ["</w>"]
    while len(sequence) > 1:
        adjacent_pairs = {(sequence[index], sequence[index + 1]) for index in range(len(sequence) - 1)}
        best_pair = min(adjacent_pairs, key=lambda pair: merge_rules.get(pair, float("inf")))
        if best_pair not in merge_rules:
            break
        first_token, second_token = best_pair
        merged_sequence = []
        index = 0
        while index < len(sequence):
            if index + 1 < len(sequence) and sequence[index] == first_token and sequence[index + 1] == second_token:
                merged_sequence.append(first_token + second_token)
                index += 2
            else:
                merged_sequence.append(sequence[index])
                index += 1
        sequence = merged_sequence
    return sequence


def detokenise(token_ids, id_to_token):
    words = []
    current_word = ""
    for token_id in token_ids:
        piece = id_to_token[token_id]
        if piece == "</w>":
            if current_word:
                words.append(current_word)
                current_word = ""
        elif piece in {"<bos>", "<eos>"}:
            continue
        elif piece == "unk":
            current_word += "[UNK]"
        else:
            current_word += piece
    if current_word:
        words.append(current_word)
    return " ".join(words)


merge_rules = load_merge_rules(CORPUS_DIR / "MergeRules.txt")
vocab, token2id, id2token = load_vocabulary(CORPUS_DIR / "Vocab.txt")
