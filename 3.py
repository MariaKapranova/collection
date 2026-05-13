"""
Написать программу, которая удаляет из списка все дубликаты,
сохранив исходный порядок элементов.
"""

words = ["яблоко", "банан", "яблоко", "вишня", "банан", "яблоко", "вишня", "дом", "дом"]
uniq_words = []

for word in words:
    if word not in uniq_words:
        uniq_words.append(word)

print(uniq_words)