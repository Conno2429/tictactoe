import sys

def select_mode():
    print("Enter number of players (enter / to exit): ")
    input_num = input()

    if input_num == "/":
        print("Exiting...")
        sys.exit()
    elif int(input_num) == 1:
        return 1
    elif int(input_num) == 2:
        return 2
    else:
        print("Invalid input. Try again.")
        return select_mode()

def select_symbol():
    print("Player 1, select your symbol (X or O, enter / to exit): ")
    input_symbol = input()

    if input_symbol == "/":
        print("Exiting...")
        sys.exit()
    elif input_symbol not in ("X", "O"):
        print("Invalid input. Try again.")
        return select_symbol()

    return input_symbol

