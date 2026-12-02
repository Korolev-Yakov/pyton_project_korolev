def read_positive_int(prompt: str) -> int:
    """Считывает целое положительное число с обработкой ошибок ввода."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Ошибка: число должно быть положительным (больше 0).")
                continue
            return value
        except ValueError:
            print("Ошибка: введите корректное целое число.")


def main() -> None:
    number = read_positive_int("Введите целое положительное число: ")

    # Двузначное число лежит в диапазоне от 10 до 99 включительно,
    # а чётное делится на 2 без остатка
    is_even_two_digit = (10 <= number <= 99) and (number % 2 == 0)

    print(
        f"Высказывание «Число {number} является чётным двузначным» истинно: "
        f"{is_even_two_digit}"
    )


if __name__ == "__main__":
    main()