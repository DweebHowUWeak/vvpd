import sys
import random
import re
import logging


# Программа для вывода уникальных элементов двух массивов
def setup_logging():
    """Настройка системы логирования."""
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)

    console_format = logging.Formatter(
        "%(levelname)s: %(message)s"
    )

    file_format = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | "
        "%(funcName)s:%(lineno)d | %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(console_format)

    file_handler = logging.FileHandler(
        "1.21/program.log",
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(file_format)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False

    return logger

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
    logger.info("Initialization set started")
    user_input = input(
        "Enter elements of the first set (comma-separated): "
    )
    user_input = re.sub(r'\s+', '', user_input)
    user_set = set(user_input.split(','))

    if security_check(user_set):
        logger.warning("Wrong set value")
        print("Error: The set is empty. Try again.")
        return input_set()

    logger.info("Set successfully initialized")
    print(user_set)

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

    logger.info("Sets successfully generated")


    return first_set, second_set


def main():
    """Основное меню программы."""
    logger.info("Program started")
    first_set = set()
    second_set = set()

    while True:
        print("Задание:")
        print("1. vvod 2. rnd 3. vivod 0. exit")

        menu_item = input()

        match menu_item:
            case "0":
                logger.info("Program end")                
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
                logger.warning("Wrong menu item value")
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    logger = setup_logging()
    main()
