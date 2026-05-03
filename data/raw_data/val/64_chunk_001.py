from collections import Counter
import numpy as np
import torch
from torch.utils.data import random_split, DataLoader, TensorDataset


with open("data\corpus\MergeRules.txt", "r") as f:
    merge_rules = {tuple(line.split()): idx for idx, line in enumerate(f)}


vocab = []
with open("data\corpus\Vocab.txt", "r", encoding="utf-8") as f:
    for tok in f:
        vocab.append(tok.strip())

token2id = {v: k for k, v in enumerate(vocab)}
id2token = {k: v for k, v in enumerate(vocab)}


def tok_id(pieces):

    ids = []
    for p in pieces:

        if p in token2id:
            ids.append(token2id[p])
        else:
            ids.append(token2id["unk"])
    return ids

def bpe_encode(word: str, merge_rules: dict):

    seq = list(word) + ["</w>"]

    while True:

        pairs = {(seq[i], seq[i + 1]) for i in range(len(seq) - 1)}

        required = min(pairs, key=lambda p: merge_rules.get(p, float("inf"))) # cheks the min index of merges as the order shld be maintained
        if required not in merge_rules:
            break

        first, second = required
        new_seq, i = [], 0
        while i < len(seq):
            if i < len(seq) - 1 and seq[i] == first and seq[i + 1] == second:
                new_seq.append(first + second)
                i += 2
            else:
                new_seq.append(seq[i])
                i += 1
        seq = new_seq
    return seq


# bpe_decode = bpe_encode


def detokenise(ids):
    pieces = [id2token[i] for i in ids]
    words, buff = [], ""
    for p in pieces:
        if p == "</w>":
            if buff:
                words.append(buff)
                buff = ""
        elif p in ("<bos>", "<eos>"):
            continue
        elif p == "unk":
            buff += "[UNK]"
        else:
            buff += p
    if buff:
        words.append(buff)
    return " ".join(words)
