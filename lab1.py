import math
import sys


# Программа для расчёта длины окружности и площади круга


def calculate_length(radius):
    """Рассчитывает и выводит длину окружности."""
    circumference = 2 * math.pi * radius
    print("Длина окружности:", circumference)


def calculate_area(radius):
    """Рассчитывает и выводит площадь круга."""
    area = math.pi * radius ** 2
    print("Площадь круга:", area)


def get_radius():
    """Считывает аргумент и проверяет его корректность условиям."""
    if len(sys.argv) < 2:
        print("Не указан радиус")
        sys.exit(4)

    if len(sys.argv) > 2:
        print("Передано слишком много аргументов")
        sys.exit(3)

    argument = sys.argv[1]

    try:
        radius = float(argument)
    except ValueError:
        print("Можно использовать только числовые значения")
        sys.exit(2)

    if radius <= 0:
        print("Радиус должен быть больше 0")
        sys.exit(1)

    return radius


def main():
    """Запустить программу."""
    radius = get_radius()

    calculate_length(radius)
    calculate_area(radius)


if __name__ == "__main__":
    main()