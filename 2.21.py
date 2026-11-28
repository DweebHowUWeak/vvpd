
import sys
import numpy as np


# Программа для вывода повторяющихся элементов первого массива,
# отсутствующих во втором массиве.


def security_input(user_input):
    """Проверка безопасности ввода пользователя."""
    return user_input.isnumeric()


def security_rows_and_cols(number):
    """Проверка размеров массива."""
    if number.isdigit() and int(number) > 0:
        return True

    print("Number of rows and columns must be positive integers.")
    return False


def input_rows_and_cols():
    """Инициализация размеров массива пользователем."""
    while True:
        print("Enter the number of rows:")
        rows = input()

        if security_rows_and_cols(number=rows):
            break

    while True:
        print("Enter the number of columns:")
        cols = input()

        if security_rows_and_cols(number=cols):
            break

    return int(rows), int(cols)


def input_array():
    """Инициализация массива пользователем."""
    rows, cols = input_rows_and_cols()

    user_array = np.zeros((rows, cols), dtype=int)

    print("Enter the elements of the array:")

    for i in range(rows):
        j = 0

        while j < cols:
            print(f"Element at position ({i}, {j}):")
            user_input = input()

            if security_input(user_input):
                user_array[i][j] = int(user_input)
                j += 1
            else:
                print("Invalid input. Please enter a numeric value.")

    print("Your array has been created:")
    print(user_array)

    return user_array


def random_arrays():
    """Генерация двух случайных массивов."""
    rows, cols = input_rows_and_cols()

    first_array = np.random.randint(0, 100, size=(rows, cols))
    print("First array:")
    print(first_array)

    second_array = np.random.randint(0, 100, size=(rows, cols))
    print("Second array:")
    print(second_array)

    print("Your arrays have been generated.")

    return first_array, second_array


def duplicate_check(first_array, second_array):
    """Поиск повторяющихся элементов первого массива,
    отсутствующих во втором массиве."""

    duplicates, repeat_number = np.unique(
        first_array,
        return_counts=True
    )

    duplicates = duplicates[repeat_number > 1]
    result = np.setdiff1d(duplicates, second_array)

    print(
        "Duplicates in the first array "
        "that are not in the second array:"
    )
    print(result)

    return result


def main():
    """Основное меню программы."""
    first_array = np.zeros((0, 0), dtype=int)
    second_array = np.zeros((0, 0), dtype=int)

    print("This program finds duplicates in the first array.\n")

    while True:
        print("\nMenu:")
        print("1. Input array manually")
        print("2. Generate random arrays")
        print("3. Find duplicates in first array")
        print("0. Exit")

        menu_item = input("Choose an option: ")

        match menu_item:
            case "1":
                print("Input the first array:")
                first_array = input_array()

                print("Input the second array:")
                second_array = input_array()

            case "2":
                first_array, second_array = random_arrays()

            case "3":
                duplicate_check(first_array, second_array)

            case "0":
                print("Goodbye!")
                sys.exit()

            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
