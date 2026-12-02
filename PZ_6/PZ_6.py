import random

def first_less_than_last(lst):
    last_elem = lst[-1]
    i = 0
    while True:
        if i >= len(lst):
            return 0
        if lst[i] < last_elem:
            return lst[i]
        i += 1

lst = []
while True:
    num = random.randint(-20, 20)
    if num != 0:
        lst.append(num)
    if len(lst) == 10:
        break

print("Список A:", lst)
print("Результат:", first_less_than_last(lst))