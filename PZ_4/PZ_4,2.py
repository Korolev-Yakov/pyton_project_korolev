# Даны положительные числа A и B (A > B). На отрезке длины A размещено
# максимально возможное количество отрезков длины B (без наложений).
# Не используя операции умножения и деления, найти длину незанятой части отрезка A.

while True:
    try:
        a = float(input("Введите положительное число A: "))
        if a > 0:
            break
        else:
            print("Ошибка: число A должно быть больше 0")
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        b = float(input("Введите положительное число B (A > B): "))
        if b > 0 and a > b:
            break
        elif b <= 0:
            print("Ошибка: число B должно быть больше 0")
        else:
            print("Ошибка: число A должно быть больше числа B")
    except ValueError:
        print("Число введено неправильно")

remainder = a
while remainder >= b:
    remainder -= b

print("Длина незанятой части отрезка A:", round(remainder, 10))