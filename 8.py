
"""
Необходимо написать упрощенную версию алгоритма RLE. Алгоритм RLE объединяет подряд идущие символы в коэффициент и символ.

Примеры:
a s s s d ddsssddd -> 1a3s3d3s3d
aaabbbbccccc  -> 3a4b5c
abcba         -> 1a1b1c1b1a
"""
from itertools import count

str_user = 'asssdddsssddd'
str2= ''

#print(len(str_user))
i=0
n = 1

for i in range(1, len(str_user)):
    #print(i, str_user[i], i-1, str_user[i-1])

    if str_user[i] == str_user[i - 1]:
        n += 1
        #print(f'= {n}')


    else:
        str2 += str(n)
        str2 += str_user[i-1]
        n = 1
        #print(f'= {n}')

result = str2 + str(n)  + str_user[-1]
print(result)

