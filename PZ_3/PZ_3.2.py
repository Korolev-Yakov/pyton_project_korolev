# Даны три переменные вещественного типа: A, B, C. Если их значения
# упорядочены по возрастанию, то удвоить их; в противном случае заменить
# значение каждой переменной на противоположное. Вывести новые значения A, B, C

while True:
    try:
        a = float(input("Введите вещественное число A: "))
        break
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        b = float(input("Введите вещественное число B: "))
        break
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        c = float(input("Введите вещественное число C: "))
        break
    except ValueError:
        print("Число введено неправильно")

if a < b < c:
    a *= 2
    b *= 2
    c *= 2
else:
    a = -a
    b = -b
    c = -c

print("Новые значения A, B, C:", a, b, c)