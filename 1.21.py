import sys
import random

def security_check(user_set):
    if '' in user_set:
        return True
    else:
        return False
     

def symmetric_difference(first_set, second_set):
    difference = first_set ^ second_set
    return difference

def input_set():
    A = input("Enter elements of the first set (comma-separated): ")
    user_set = set(A.split(','))
    if security_check(user_set) == True:
        print("Error: The set is empty.Try again.")
        return input_set()
    else:
        print("Your's set is exist")
        return user_set

def random_sets(number_of_elements):
    first_set = set(random.randint(1, 100) for _ in range(number_of_elements))
    second_set = set(random.randint(1, 100) for _ in range(number_of_elements))
    print("Your's sets are generate")
    return first_set, second_set

def main():
    first_set = set()
    second_set = set()
    while True:
        print("Задание:")
        print("1.vvod 2.rnd 3.vivod 0.exit")
        
        menu_item = input() 
        match menu_item:
            case "0":
                print ("GoodBay")
                sys.exit()
            case "1": 
                first_set = input_set()
                second_set = input_set()
                
            case "2": 
                print ("Enter the number of elements in the sets:")
                number_of_elements = int(input())
                first_set, second_set = random_sets(number_of_elements)
                
            case "3": 
                result = symmetric_difference(first_set, second_set)
                print("Symmetric difference:", result)
            
            case _: 
                print("Invalid option. Please try again.")
                    


if __name__ == "__main__":
    main()