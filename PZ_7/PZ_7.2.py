# Дана строка, состоящая из русских слов, набранных заглавными буквами и
# разделенных пробелами (одним или несколькими). Вывести строку, содержащую
# эти же слова, разделенные одним пробелом и расположенные в алфавитном порядке.

def sort_words_alpha(s):
    words = s.split()
    sorted_words = sorted(words)
    return " ".join(sorted_words)

while True:
    text = input("Введите строку из русских заглавных слов: ")
    words = text.split()
    if len(words) > 0:
        break
    print("Ошибка: введите хотя бы одно слово.")

print("Результат:", sort_words_alpha(text))