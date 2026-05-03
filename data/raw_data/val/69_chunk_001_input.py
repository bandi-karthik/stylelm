from collections import Counter

TRAIN_TEXT_PATH = "data/corpus/Final_Train_Text.txt"
MERGE_RULES_PATH = "data/corpus/MergeRules.txt"
VOCAB_PATH = "data/corpus/Vocab.txt"
SPECIAL_TOKENS = ["unk", "<pad>", "</w>", "<bos>", "<eos>"]


def load_word_counts(path):
    word_counts = Counter()
    with open(path, "r", encoding="utf-8") as file_obj:
        for line in file_obj:
            for word in line.split():
                word_counts[tuple(word.lower()) + ("</w>",)] += 1
    return word_counts


def most_frequent_adjacent_pair(word_counts):
    pair_counts = Counter()
    for pieces, frequency in word_counts.items():
        for left_piece, right_piece in zip(pieces, pieces[1:]):
            if right_piece != "</w>":
                pair_counts[(left_piece, right_piece)] += frequency
    if not pair_counts:
        return None
    return pair_counts.most_common(1)[0][0]


def merge_pair_in_vocabulary(word_counts):
    pair = most_frequent_adjacent_pair(word_counts)
    if pair is None:
        return None, None
    left_piece, right_piece = pair
    merged_piece = left_piece + right_piece
    updated_counts = Counter()
    for pieces, frequency in word_counts.items():
        merged_word = []
        index = 0
        while index < len(pieces):
            if index + 1 < len(pieces) and pieces[index] == left_piece and pieces[index + 1] == right_piece:
                merged_word.append(merged_piece)
                index += 2
            else:
                merged_word.append(pieces[index])
                index += 1
        updated_counts[tuple(merged_word)] += frequency
    return updated_counts, pair


words = load_word_counts(TRAIN_TEXT_PATH)
merges = []
for _ in range(20000):
    words, selected_pair = merge_pair_in_vocabulary(words)
    if selected_pair is None:
        break
    merges.append(selected_pair)

with open(MERGE_RULES_PATH, "w", encoding="utf-8") as file_obj:
    for left_piece, right_piece in merges:
        file_obj.write(f"{left_piece} {right_piece}\n")

token_set = set(SPECIAL_TOKENS)
for word_pieces in words.keys():
    token_set.update(piece for piece in word_pieces if piece != "</w>")
ordered_tokens = SPECIAL_TOKENS + [left + right for left, right in merges if left + right not in SPECIAL_TOKENS]
ordered_tokens.extend(token for token in sorted(token_set) if token not in ordered_tokens)
with open(VOCAB_PATH, "w", encoding="utf-8") as file_obj:
    file_obj.write("\n".join(ordered_tokens) + "\n")
