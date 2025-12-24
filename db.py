import math

print("=" * 50)
print("ПРОСТОЙ КАЛЬКУЛЯТОР ПОГРЕШНОСТЕЙ")
print("=" * 50)
print("Формулы:")
print("Сложение/вычитание: Δc = √(Δa² + Δb²)")
print("Умножение/деление: Δc = |c| * √((Δa/a)² + (Δb/b)²)")
print("=" * 50)

# Список для хранения результатов
results = []

while True:
    print("\nВыберите операцию:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Квадратный корень (√)")
    print("7. Показать историю")
    print("8. Выйти")

    choice = input("Ваш выбор (1-8): ")

    if choice == '8':
        print("Выход из программы.")
        break

    elif choice == '7':
        if not results:
            print("История пуста.")
        else:
            print("\nИстория результатов:")
            for i, (val, err) in enumerate(results, 1):
                print(f"{i}. {val} ± {err}")
        continue

    # Ввод первого числа
    print("\n--- Первое число ---")
    x1 = float(input("Введите значение: "))
    dx1 = float(input("Введите абсолютную погрешность: "))

    result = 0
    error = 0

    if choice == '1':  # Сложение
        print("\n--- Второе число ---")
        x2 = float(input("Введите значение: "))
        dx2 = float(input("Введите абсолютную погрешность: "))

        result = x1 + x2
        error = math.sqrt(dx1 ** 2 + dx2 ** 2)

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {error / abs(result) * 100:.2f}%")

    elif choice == '2':  # Вычитание
        print("\n--- Второе число ---")
        x2 = float(input("Введите значение: "))
        dx2 = float(input("Введите абсолютную погрешность: "))

        result = x1 - x2
        error = math.sqrt(dx1 ** 2 + dx2 ** 2)

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {error / abs(result) * 100:.2f}%")

    elif choice == '3':  # Умножение
        print("\n--- Второе число ---")
        x2 = float(input("Введите значение: "))
        dx2 = float(input("Введите абсолютную погрешность: "))

        result = x1 * x2
        rel_error = math.sqrt((dx1 / x1) ** 2 + (dx2 / x2) ** 2)
        error = abs(result) * rel_error

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {rel_error * 100:.2f}%")

    elif choice == '4':  # Деление
        print("\n--- Второе число ---")
        x2 = float(input("Введите значение: "))
        dx2 = float(input("Введите абсолютную погрешность: "))

        if x2 == 0:
            print("Ошибка: деление на ноль!")
            continue

        result = x1 / x2
        rel_error = math.sqrt((dx1 / x1) ** 2 + (dx2 / x2) ** 2)
        error = abs(result) * rel_error

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {rel_error * 100:.2f}%")

    elif choice == '5':  # Возведение в степень
        n = float(input("Введите степень (точное число): "))

        result = x1 ** n
        rel_error = abs(n) * (dx1 / abs(x1))
        error = abs(result) * rel_error

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {rel_error * 100:.2f}%")

    elif choice == '6':  # Квадратный корень
        if x1 < 0:
            print("Ошибка: корень из отрицательного числа!")
            continue

        result = math.sqrt(x1)
        rel_error = 0.5 * (dx1 / abs(x1))
        error = abs(result) * rel_error

        print(f"\nРезультат: {result} ± {error}")
        print(f"Относительная погрешность: {rel_error * 100:.2f}%")

    else:
        print("Неверный выбор. Попробуйте снова.")
        continue

    # Сохраняем результат
    results.append((result, error))

    # Спросить, использовать ли результат дальше
    use_next = input("\nИспользовать этот результат в следующей операции? (да/нет): ").lower()
    if use_next == 'да':
        # Пропускаем ввод первого числа в следующей операции
        # (в реальной программе это было бы сложнее, оставим простой вариант)
        print("В следующей операции начните заново.")

    print("-" * 50)