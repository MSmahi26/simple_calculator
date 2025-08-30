import colorama
from colorama import Fore,Back
colorama.init(autoreset=True)

# Simple Calculator Program

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

while True:
    print(Fore.WHITE+Back.RED+"    Simple Calculator     ".upper())
    print("1. Add".upper())
    print("2. Subtract".upper())
    print("3. Multiply".upper())
    print("4. Divide".upper())
    print("5. ❌❌ Exit ❌❌".upper())

    choice = input("Enter choice (1-5): ")

    if choice == "5":
        print("Exiting... Goodbye!")
        break

    if choice in ("1", "2", "3", "4"):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        if choice == "1":
            print(Fore.GREEN+"Result:", add(num1, num2))
        elif choice == "2":
            print(Fore.GREEN+"Result:", subtract(num1, num2))
        elif choice == "3":
            print(Fore.GREEN+"Result:", multiply(num1, num2))
        elif choice == "4":
            print(Fore.GREEN+"Result:", divide(num1, num2))
    else:
        print(Fore.RED+"Invalid choice. Please select from 1 to 5 ❌ ❌.")
