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


#def duplicate_check(first_list, second_list):
#    """Проверка на дубликаты в двух списках."""

def input_array():
    """Инициализация массива пользователем."""
    
    
    print("Enter the number of rows:")
    rows = int(input())
    print("Enter the number of columns:")
    cols = int(input())

    user_array = np.zeros((rows, cols), dtype=int)
    print("Enter the elements of the array:")
    for i in range(rows):
        j = 0
        while (j < cols):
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

def random_arrays(number_of_elements):
    """Генерация двух случайных массивов."""
    

    print("Your arrays have been generated.")

    return first_array, second_array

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
                print("Enter the number of elements in the arrays:")
                number_of_elements = int(input())
                first_array, second_array = random_arrays(number_of_elements)
            case "3":
                duplicate_check(first_array, second_array)
            case "0":
                print("Goodbye!")
                sys.exit()
            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()