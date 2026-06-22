def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the quotient of a and b."""
    if b == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")
    return a / b

def calculate(operator, a, b):
    """Perform the specified operation on a and b."""
    if operator == '+':
        return add(a, b)
    elif operator == '-':
        return subtract(a, b)
    elif operator == '*':
        return multiply(a, b)
    elif operator == '/':
        return divide(a, b)
    else:
        raise ValueError("Invalid operator. Supported: +, -, *, /.")

def get_number(prompt):
    """Prompt the user for a number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_operation():
    """Prompt the user for an operation and return it."""
    valid_operations = ['+', '-', '*', '/']
    while True:
        op = input("Enter an operation (+, -, *, /): ").strip()
        if op in valid_operations:
            return op
        print("Invalid operation. Please enter one of: +, -, *, /.\n")

def display_result(num1, operator, num2, result):
    """Pretty-print the result of the calculation."""
    def fmt(n):
        return int(n) if n == int(n) else round(n, 6)
    print(f"\nResult: {fmt(num1)} {operator} {fmt(num2)} = {fmt(result)}")

def clear_history(history):
    """Clear the calculation history."""
    history.clear()
    print("\nCalculation history cleared.")

def show_history(history):
    """Display past calculations."""
    if not history:
        print("\nNo calculations yet.")
        return
    print("\n--- Calculation History ---")
    for i, entry in enumerate(history, 1):
        print(f"{i}. {entry}")
    print("---------------------------")

def display_menu():
    """Display the main menu."""
    print("\nWelcome to SyntecxHub Calculator!")

# ---------- Main Program ----------

def main():
    history = []

    display_menu()

    while True:
        print("\nOPTIONS:")
        print("  [1] Perform a calculation")
        print("  [2] View history")
        print("  [3] Clear history")
        print("  [4] Exit")

        choice = input("\nEnter your choice (1/2/3/4): ").strip()

        if choice == '1':
            print("\n--- New Calculation ---")
            num1     = get_number("Enter first number  : ")
            operator = get_operation()
            num2     = get_number("Enter second number : ")

            try:
                result = calculate(operator, num1, num2)
                display_result(num1, operator, num2, result)

                def fmt(n):
                    return int(n) if n == int(n) else round(n, 6)
                record = f"{fmt(num1)} {operator} {fmt(num2)} = {fmt(result)}"
                history.append(record)

            except ZeroDivisionError as e:
                print(f"\n[!] Math Error: {e}")
            except ValueError as e:
                print(f"\n[!] Error: {e}")

        elif choice == '2':
            show_history(history)

        elif choice == '3':
            clear_history(history)

        elif choice == '4':
            print("\nThank you for using SyntecxHub Calculator. Goodbye!\n")
            break

        else:
            print("\n[!] Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
