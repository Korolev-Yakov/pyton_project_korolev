import random

def get_int(text, low, high):
    while True:
        try:
            x = int(input(text))
            if low <= x <= high:
                return x
            print("Ошибка: неверное значение.")
        except ValueError:
            print("Ошибка: введите целое число.")

def shift_left(lst, k):
    res = []
    i = k
    while True:
        if i >= len(lst):
            break
        res.append(lst[i])
        i += 1

    j = 0
    while True:
        if j >= k:
            break
        res.append(lst[j])
        j += 1

    return res

n = get_int("Введите N (>= 3): ", 3, 100)
k = get_int(f"Введите K (1 < K < 4 и K < {n}): ", 2, min(3, n - 1))

lst = []
while True:
    lst.append(random.randint(1, 30))
    if len(lst) == n:
        break

shifted = shift_left(lst, k)

print("Исходный список:", lst)
print(f"Список после сдвига влево на {k}:", shifted)