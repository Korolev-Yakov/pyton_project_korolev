# Описать функцию PowerA3(A, B), вычисляющую третью степень числа A и
# возвращающую ее в переменную B (A — входной, B — выходной параметр;
# оба параметра являются вещественными). С помощью этой функции найти
# третьи степени пяти данных чисел.

def PowerA3(A, B):
    B = A ** 3
    return B

def input_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: нужно ввести вещественное число. Попробуйте снова.")

numbers = []
for i in range(1, 6):
    val = input_float(f"Введите вещественное число №{i}: ")
    numbers.append(val)

for i, a in enumerate(numbers, start=1):
    b = 0.0
    b = PowerA3(a, b)
    print(f"Число {i}: A = {a}, третья степень B = {b}")