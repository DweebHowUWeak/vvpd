def symmetric_difference(first_set, second_set):
    difference = first_set ^ second_set
    return difference

def input_sets():
    a = input("Enter elements of the first set (comma-separated): ")
    b = input("Enter elements of the second set (comma-separated): ")
    first_set = set(a.split(','))
    second_set = set(b.split(','))
    return first_set, second_set


if __name__ == "__main__":
    first_set, second_set = input_sets()
    result = symmetric_difference(first_set, second_set)
    print("Symmetric Difference:", result)