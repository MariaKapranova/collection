"""
Дана строка текста (или введённая через консоль). Программа должна вернуть словарь с четырьмя ключами:
"гласные",
"согласные",
"цифры",
"пунктуация".
Значения — количество символов каждого типа в строке.
"""

user_str = "Тест словаря Номер 1."

low_user_str = (user_str.lower()).replace(" ", "")

vowels = "аеёиоуыэюя"

punctuation = ['.', ',', '!', '?']
user_dict = {
    "гласные": 0,
    "согласные": 0,
    "цифры": 0,
    "пунктуация": 0
}

for i in low_user_str:
    if i.isalpha():
        if i in vowels:
            user_dict["гласные"] += 1
        else:
            user_dict["согласные"] += 1
    elif i in punctuation:
        user_dict["пунктуация"] += 1
    else:
        user_dict["цифры"] += 1

print(user_dict)