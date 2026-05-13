"""

Написать программу, которая получает на вход строку и возвращает словарь, где:
ключи — символы из этой строки;

значения — количество раз, сколько каждый символ встречается.
"""

my_dict = {}

user_str =input("Напишите что-нибудь: ")

for symbol in user_str:
    if symbol in my_dict:
        my_dict[symbol] += 1
    else:
        my_dict[symbol] = 1

print(my_dict)