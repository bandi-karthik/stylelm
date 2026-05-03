from collections import Counter
from pathlib import Path


CORPUS_PATH = Path("data") / "corpus" / "Final_Train_Text.txt"
MERGE_RULES_PATH = Path("data") / "corpus" / "MergeRules.txt"
VOCAB_PATH = Path("data") / "corpus" / "Vocab.txt"
NUM_MERGES = 20000


def load_word_counts(path):
    word_counts = Counter()

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            for word in line.split():
                pieces = tuple(word.lower()) + ("</w>",)
                word_counts[pieces] += 1

    return word_counts


def get_most_common_pair(words):
    pair_counts = Counter()

    for pieces, count in words.items():
        for first, second in zip(pieces, pieces[1:]):
            if second == "</w>":
                continue
            pair_counts[(first, second)] += count

    if not pair_counts:
        return None, None

    return pair_counts.most_common(1)[0][0]


def merge_pair_in_vocab(words, first, second):
    merged_token = first + second
    updated_words = Counter()

    for pieces, count in words.items():
        new_pieces = []
        index = 0

        while index < len(pieces):
            if index + 1 < len(pieces) and pieces[index] == first and pieces[index + 1] == second:
                new_pieces.append(merged_token)
                index += 2
            else:
                new_pieces.append(pieces[index])
                index += 1

        updated_words[tuple(new_pieces)] += count

    return updated_words


def learn_bpe_merges(words, max_merges):
    merges = []

    for _ in range(max_merges):
        first, second = get_most_common_pair(words)
        if first is None:
            break

        words = merge_pair_in_vocab(words, first, second)
        merges.append((first, second))

    return words, merges


def build_ordered_vocab(words, merges):
    token_set = {"unk", "<pad>", "</w>", "<bos>", "<eos>"}

    for pieces in words:
        for piece in pieces:
            if piece != "</w>":
                token_set.add(piece)

    ordered_tokens = ["unk", "<pad>", "</w>", "<bos>", "<eos>"]

    for first, second in merges:
        merged_token = first + second
        if merged_token not in ordered_tokens:
            ordered_tokens.append(merged_token)

    for token in sorted(token_set):
        if token not in ordered_tokens:
            ordered_tokens.append(token)

    return ordered_tokens


def save_merge_rules(merges, path):
    with open(path, "w", encoding="utf-8") as file:
        for first, second in merges:
            file.write(f"{first} {second}\n")


def save_vocab(tokens, path):
    with open(path, "w", encoding="utf-8") as file:
        for token in tokens:
            file.write(token + "\n")


if __name__ == "__main__":
    words = load_word_counts(CORPUS_PATH)
    print(len(words))

    final_words, learned_merges = learn_bpe_merges(words, NUM_MERGES)
    ordered_tokens = build_ordered_vocab(final_words, learned_merges)

    save_merge_rules(learned_merges, MERGE_RULES_PATH)
    save_vocab(ordered_tokens, VOCAB_PATH)
