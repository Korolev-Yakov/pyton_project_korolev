def read_positive_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue

        if value <= 0:
            print("Ошибка: число N должно быть больше 0.")
            continue

        return value


def main() -> None:
    n = read_positive_int("Введите целое число N (> 0): ")

    total_sum = 1.0  # Начальное слагаемое 1
    factorial = 1    # Текущий факториал i!

    # Один цикл: на каждом шаге домножаем факториал на i и прибавляем 1 / i!
    for i in range(1, n + 1):
        factorial *= i
        total_sum += 1.0 / factorial

    print(f"Приближённое значение суммы: {total_sum}")


if __name__ == "__main__":
    main()