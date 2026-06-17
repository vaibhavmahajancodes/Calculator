"""
=========================================
        Advanced Python Calculator
=========================================
Features:
- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Exponentiation
- Square Root
- Calculation History
- Clear History
- Exception Handling
- Menu Driven Interface
=========================================
"""

import math

# List to store calculation history
history = []


# ----------------------------
# Calculator Functions
# ----------------------------

def add(a, b):
    """Return addition of two numbers."""
    return a + b


def subtract(a, b):
    """Return subtraction of two numbers."""
    return a - b


def multiply(a, b):
    """Return multiplication of two numbers."""
    return a * b


def divide(a, b):
    """Return division of two numbers."""
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b


def modulus(a, b):
    """Return modulus of two numbers."""
    if b == 0:
        raise ZeroDivisionError("Modulus by zero is not allowed.")
    return a % b


def power(a, b):
    """Return exponentiation result."""
    return a ** b


def square_root(a):
    """Return square root of a number."""
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(a)


# ----------------------------
# History Functions
# ----------------------------

def show_history():
    """Display calculation history."""
    if not history:
        print("\nNo calculations found in history.\n")
        return

    print("\n===== Calculation History =====")
    for index, item in enumerate(history, start=1):
        print(f"{index}. {item}")
    print("===============================\n")


def clear_history():
    """Clear calculation history."""
    history.clear()
    print("\nHistory cleared successfully.\n")


# ----------------------------
# Helper Function
# ----------------------------

def get_number(prompt):
    """
    Safely get numeric input from user.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")


# ----------------------------
# Menu Function
# ----------------------------

def display_menu():
    """Display calculator menu."""
    print("\n========== CALCULATOR MENU ============")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Exponentiation (**)")
    print("7. Square Root (√)")
    print("8. Show History")
    print("9. Clear History")
    print("0. Exit")
    print("========================================")


# ----------------------------
# Main Program
# ----------------------------

def main():
    """Main calculator application."""

    print("=" * 45)
    print("   WELCOME TO ADVANCED CALCULATOR")
    print("=" * 45)

    while True:
        display_menu()

        choice = input("Enter your choice (0-9): ")

        try:

            # Addition
            if choice == "1":
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                result = add(a, b)

                expression = f"{a} + {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Subtraction
            elif choice == "2":
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                result = subtract(a, b)

                expression = f"{a} - {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Multiplication
            elif choice == "3":
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                result = multiply(a, b)

                expression = f"{a} * {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Division
            elif choice == "4":
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                result = divide(a, b)

                expression = f"{a} / {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Modulus
            elif choice == "5":
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                result = modulus(a, b)

                expression = f"{a} % {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Exponentiation
            elif choice == "6":
                a = get_number("Enter base number: ")
                b = get_number("Enter exponent: ")

                result = power(a, b)

                expression = f"{a} ** {b} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Square Root
            elif choice == "7":
                a = get_number("Enter a number: ")

                result = square_root(a)

                expression = f"√{a} = {result}"
                history.append(expression)

                print(f"\n✅ Result: {result}")

            # Show History
            elif choice == "8":
                show_history()

            # Clear History
            elif choice == "9":
                clear_history()

            # Exit
            elif choice == "0":
                print("\nThank you for using Advanced Calculator!")
                print("Goodbye! 👋")
                break

            else:
                print("❌ Invalid menu choice. Please select between 0-9.")

        except ZeroDivisionError as error:
            print(f"❌ Error: {error}")

        except ValueError as error:
            print(f"❌ Error: {error}")

        except Exception as error:
            print(f"❌ Unexpected Error: {error}")


# Run Program
if __name__ == "__main__":
    main()
