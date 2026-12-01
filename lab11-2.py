text = input("введите слова через пробел:")
words = text.split()
word = sorted(words,key=len)
groups = {}
previous_length = None
for word in words:
    length = len(word)
    if length != previous_length:
        groups[length] = []
        previous_length = length
    groups[length].append(word)
for length in sorted(groups):
    print(length,"букв:", groups[length])