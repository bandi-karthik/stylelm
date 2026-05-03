def group_anagrams(words):
    groups = {}
    for word in words:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def decode_length_prefixed_string(encoded_text):
    decoded_words = []
    for index, character in enumerate(encoded_text):
        if character == '#':
            word_length = int(encoded_text[index - 1])
            decoded_words.append(encoded_text[index + 1:index + word_length + 1])
    return decoded_words


empty_list = []
if not empty_list:
    print('yes')

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
for word in words:
    print(tuple(sorted(word)))
    if sorted(word) == 'abt':
        print('yes')

print(group_anagrams(words))
print(''.join(['1']))
print(decode_length_prefixed_string('4#neet4#code4#love3#you'))
