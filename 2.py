"""
Дана строка текста (или введённая через консоль).
 Программа должна вернуть новую строку, в которой порядок слов будет обратным.
Пример:
"Python is really cool" → "cool really is Python".
"""

user_str = "Python is really cool"
list_user_str = user_str.split(" ")
reversed_user_str = list_user_str[::-1]
print(reversed_user_str)