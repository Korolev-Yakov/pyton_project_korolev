def read_positive_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            print("Ошибка: введите положительное число.")
            continue

        if value <= 0:
            print("Ошибка: число должно быть больше 0.")
            continue

        return value


def main() -> None:
    while True:
        a = read_positive_float("Введите длину отрезка A (> 0): ")
        b = read_positive_float("Введите длину отрезка B (> 0): ")

        if a > b:
            break
        print("Ошибка: по условию должно выполняться A > B. Повторите ввод.")

    remainder = a
    # Вычитаем длину B, пока оставшийся кусок не станет меньше B
    while remainder >= b:
        remainder -= b

    # round(..., 10) убирает погрешность вещественных чисел в Python (например, 0.30000000000000004)
    print(f"Длина незанятой части отрезка A: {round(remainder, 10)}")


if __name__ == "__main__":
    main()