# Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
# в прописные.

def to_upper_letters(s):
    res = []
    i = 0
    while True:
        if i >= len(s):
            break
        ch = s[i]
        if ("a" <= ch <= "z") or ("а" <= ch <= "я") or ch == "ё":
            res.append(ch.upper())
        else:
            res.append(ch)
        i += 1
    return "".join(res)

while True:
    text = input("Введите строку: ")
    if text.strip():
        break
    print("Ошибка: строка не должна быть пустой.")

print("Результат:", to_upper_letters(text))