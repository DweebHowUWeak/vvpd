import sys

def menu(menu_item):
    match menu_item:
        case "0":
            print ("GoodBay")
            sys.exit(),
        case "1": 
            first_set, second_set = input_sets(),
        case "2": 
            first_set, second_set = random_sets(),
            return "Your's set are ready"
        case "3": 
            return print("Symmetric Difference:", 
                symmetric_difference(first_set, second_set))
    
    
        
    

def symmetric_difference(first_set, second_set):
    difference = first_set ^ second_set
    return difference

def input_sets():
    a = input("Enter elements of the first set (comma-separated): ")
    b = input("Enter elements of the second set (comma-separated): ")
    user_set = set(a.split(','))
    second_set = set(b.split(','))
    print("Your's sets are exist")
    return user_set, second_set

def random_sets():
    a = input("Enter elements of the first set (comma-separated): ")
    b = input("Enter elements of the second set (comma-separated): ")
    first_set = set(a.split(','))
    second_set = set(b.split(','))
    print("Your's sers are generate")
    return first_set, second_set

def main():
    print("Задание:")
    print("1.vvod 2.rnd 3.vivod 0.exit")
        
    menu_item = input() 
    menu(menu_item)   


if __name__ == "__main__":
    main()