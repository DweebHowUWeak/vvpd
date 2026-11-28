
import sys
import numpy as np


"""Элементы, которые присутствуют в нескольких экземплярах
либо только в массиве A, либо только в массиве B."""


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


def find_repeated_elements(user_array):
    """Поиск повторяющихся элементов массива."""
    duplicates, repeat_number = np.unique(
        user_array,
        return_counts=True
    )

    duplicates = duplicates[repeat_number > 1]

    return duplicates


def main():
    """Основное меню программы."""
    first_array = np.zeros((0, 0), dtype=int)
    second_array = np.zeros((0, 0), dtype=int)

    print("This program finds unique duplicates from both arrays.\n")

    while True:
        print("\nMenu:")
        print("1. Input array manually")
        print("2. Generate random arrays")
        print("3. Find duplicates from arrays")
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
                first_array = find_repeated_elements(first_array)
                second_array = find_repeated_elements(second_array)

                print("Unique repeated elements from both arrays:")
                print(np.setxor1d(first_array, second_array))

            case "0":
                print("Goodbye!")
                sys.exit()

            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
