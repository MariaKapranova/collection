"""
Пользователь вводит целое число, программа складывает все цифры числа, с полученным числом — то же самое, и так до тех пор, пока не получится однозначное число.

Примеры:

545   -> 5
12345 -> 6
"""


def summer(num):
    sum = 0
    while num > 0:
        print(f'NUM {num}')
        n = num % 10
        sum += n
        print(f'SUM {sum}')
        num //= 10
    if len(str(sum)) >= 2:
        n = sum % 10
        num = sum // 10
        sum = n + num
        print(f'last SUM {sum}')


summer(12345)



