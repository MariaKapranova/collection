"""
Пользователь в бесконечном цикле (пока не будет введена пустая строка) вводит строки вида:
 'название предмета' 'фамилия ученика' 'оценка'.
 После окончания ввода программа выводит в консоль название предмета,
  далее список учеников и все их оценки в виде таблицы.

Примеры:
Ввод:

Математика Иванов  5
Математика Иванов  4
Литература Иванов  3
Математика Петров  5
Литература Сидоров 3
Литература Петров  5
Литература Иванов  4
Математика Сидоров 3
Математика Петров  5

Результат:

Математика # вводим название предмета

# выводим список учеников и их оценки
Иванов  5 4
Петров  5 5
Сидоров 3
"""
grades = {}
while True:
    massage = input('Введите данные в формате Математика Иванов  5: ')

    if massage == "":
        break

    subject, student, grade = massage .split()

    if subject not in grades:
        grades[subject] = {}
        #print(grades)

    if student not in grades[subject]:
        grades[subject][student] = []
        #print(grades)

    grades[subject][student].append(grade)

for subject in grades:
    print(subject)
    for student in grades[subject]:
        print(student, grades[subject][student])
    print()

