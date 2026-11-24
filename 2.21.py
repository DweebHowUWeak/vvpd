import sys
import re
import random
import numpy as np

#Программа для вывода повторяющихся элементов массива
#отсутвующих в другом массиве. Пользователь может ввести два списка


def security_input(user_input):
    """Проверка безопасности ввода пользователя."""
    if user_input.isnumeric():
        return True
    return False

def security_rows_and_cols(number):
    """Проверка безопасности ввода размеров массива."""
    if number.isdigit():
        if int(number) > 0:
            return True
        else:
            print("Number of rows and columns must be positive integers.")
            return False
    else: 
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

    user_array = np.zeros((int(rows), int(cols)), dtype=int)
    print("Enter the elements of the array:")
    for i in range(int(rows)):
        j = 0
        while (j < int(cols)):
            print(f"Element at position ({i}, {j}): ")
            user_input = input()
            if security_input(user_input):
                user_array[i][j] = int(user_input)
                j += 1
            else:
                print("Invalid input. Please enter a numeric value.")
                continue
    print ("Your array has been created:")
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

#def duplicate_check(first_array, second_array):
    
    



def main():
    """Основное меню программы."""
    first_array = np.zeros((0, 0), dtype=int)
    second_array = np.zeros((0, 0), dtype=int)

    while True:
        print("\nMenu:")
        print("1. Input array manually")
        print("2. Generate random lists")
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