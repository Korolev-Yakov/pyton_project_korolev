import random

def get_int(text, low):
    while True:
        try:
            x = int(input(text))
            if x >= low:
                return x
            print("Ошибка: неверное значение.")
        except ValueError:
            print("Ошибка: введите целое число.")

def closest_pair_indices(lst):
    min_diff = abs(lst[0] - lst[1])
    idx1, idx2 = 1, 2

    i = 0
    while True:
        if i >= len(lst):
            break
        j = i + 1
        while True:
            if j >= len(lst):
                break
            diff = abs(lst[i] - lst[j])
            if diff < min_diff:
                min_diff = diff
                idx1, idx2 = i + 1, j + 1
            j += 1
        i += 1

    if idx1 > idx2:
        idx1, idx2 = idx2, idx1
    return idx1, idx2

n = get_int("Введите N (>= 2): ", 2)
lst = []
while True:
    lst.append(random.randint(1, 50))
    if len(lst) == n:
        break

i1, i2 = closest_pair_indices(lst)
print("Список:", lst)
print("Номера ближайших элементов:", i1, i2)