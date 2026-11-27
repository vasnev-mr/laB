def word_counts(text):
    counts = {}
    words = text.lower().split()
    for word in words:
        word = word.strip(".,!?;:")
        if word != "":
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_pairs(counts):
    for word in sorted(counts):
        print(word, ":", counts[word])


text = input("Введите текст: ")
counts = word_counts(text)
print_pairs(counts)