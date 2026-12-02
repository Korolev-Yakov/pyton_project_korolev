def read_float(prompt: str) -> float:
    """Считывает вещественное число с обработкой ошибок ввода."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: введите корректное вещественное число.")


def main() -> None:
    a = read_float("Введите число A: ")
    b = read_float("Введите число B: ")
    c = read_float("Введите число C: ")

    # Проверяем строгое возрастание: A < B < C
    if a < b < c:
        a *= 2
        b *= 2
        c *= 2
    else:
        a = -a
        b = -b
        c = -c

    print(f"Новые значения: A = {a}, B = {b}, C = {c}")


if __name__ == "__main__":
    main()