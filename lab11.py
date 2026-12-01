text = input("введите слова через пробел:")
words = text.split()
groups = {}
for word in words:
    length = len(word)
    if length not in groups:
        groups[length] = []
    groups[length].append(word)
for length in sorted(groups):
    print(length,"букв:",groups[length])