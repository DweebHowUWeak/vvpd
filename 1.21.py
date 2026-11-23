import sys
import random
import re


# Программа для вывода уникальных элементов двух массивов


def security_check(user_set):
    """Проверка множества на пустоту."""
    if '' in user_set:
        user_set.remove('')
        if not user_set:
            return True

    return False


def symmetric_difference(first_set, second_set):
    """Рассчет симметрической разности двух множеств."""
    return first_set ^ second_set


def input_set():
    """Инициализация множества пользователем."""
    user_input = input(
        "Enter elements of the first set (comma-separated): "
    )
    user_input = re.sub(r'\s+', '', user_input)
    user_set = set(user_input.split(','))

    if security_check(user_set):
        print("Error: The set is empty. Try again.")
        return input_set()

    print(user_set)
    print("Your set has been created.")

    return user_set


def random_sets(number_of_elements):
    """Генерация двух случайных множеств."""
    first_set = {
        random.randint(1, 100)
        for _ in range(number_of_elements)
    }
    second_set = {
        random.randint(1, 100)
        for _ in range(number_of_elements)
    }

    print("Your sets have been generated.")

    return first_set, second_set


def main():
    """Основное меню программы."""
    first_set = set()
    second_set = set()

    while True:
        print("Задание:")
        print("1. vvod 2. rnd 3. vivod 0. exit")

        menu_item = input()

        match menu_item:
            case "0":
                print("Goodbye")
                sys.exit()

            case "1":
                first_set = input_set()
                second_set = input_set()

            case "2":
                print("Enter the number of elements in the sets:")
                number_of_elements = int(input())
                first_set, second_set = random_sets(number_of_elements)

            case "3":
                result = symmetric_difference(first_set, second_set)
                print("Symmetric difference:", result)

            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
