def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError()
    return a / b


def display_menu(result):
    print()
    print("  Addition       (+)")
    print("  Subtraction    (-)")
    print("  Multiplication (*)")
    print("  Division       (/)")
    print("  C. Clear")
    print("  Q. Quit")
    print(f"Current result is: {result}")
    print()


def get_number():
    while True:
        try:
            return float(input("Enter number: "))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
