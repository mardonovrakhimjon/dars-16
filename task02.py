words = ['sal', 'alla', 'kiyik', 'lola', 'kok']

pal_words = []
for word in words:
    if word.lower() == word[::-1].lower() and word not in pal_words:
        pal_words.append(word)

print(pal_words)