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


if __name__ == "__main__":
    result = 0

    print("CALCULATOR")

    while True:
        display_menu(result)
        choice = input("Enter operation (+ - * / C Q): ").strip().upper()

        if choice == 'Q':
            print("Exiting calculator")
            break

        if choice == 'C':
            result = 0
            print("Calculator is cleared")
            continue

        if choice not in ['+', '-', '*', '/']:
            print("Invalid operation. Please try again.")
            continue

        try:
            num = get_number()
            prev_res = result

            if choice == '+':
                result = add(result, num)

            elif choice == '-':
                result = subtract(result, num)

            elif choice == '*':
                result = multiply(result, num)

            elif choice == '/':
                result = divide(result, num)

            print(f"{prev_res} {choice} {num} = {result}")
            print("Result:", result)

        except ZeroDivisionError:
            print("Error: Division by zero is not allowed")

        except ValueError:
            print("Invalid input. Please enter a valid number.")
