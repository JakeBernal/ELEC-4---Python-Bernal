
"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P6 - Recursion Toolkit
Date: December 6, 2026
"""


# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Base case: If n is 0, return 0.
#              If n is 1, return 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
#              If the first item matches the target, return True.
# Recursive call: Search the remaining list.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Recursively creates the first n Fibonacci terms.
def fibonacci_sequence(n):
    if n == 0:
        return []

    return fibonacci_sequence(n - 1) + [fibonacci(n - 1)]


def show_menu():
    print("\n" + "=" * 45)
    print("           RECURSION TOOLKIT")
    print("Student: Noel Jake Bernal | Section: IV-BSIT A")
    print("=" * 45)
    print("1. Factorial (n!)")
    print("2. Fibonacci (nth term & sequence)")
    print("3. Sum of Numbers (1 to n)")
    print("4. Recursive List Search")
    print("5. Exit")
    print("=" * 45)


def main():
    while True:
        show_menu()
        choice = input("Choose a function (1-5): ").strip()

        if choice == "1":
            try:
                n = int(input("Enter a number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(n))

            except ValueError:
                print("Invalid input. Please enter an integer.")

        elif choice == "2":
            try:
                n = int(input("Enter the number of terms: "))

                if n < 1:
                    print("Please enter a number greater than 0.")
                else:
                    sequence = fibonacci_sequence(n)

                    print("Fibonacci Sequence:", sequence)
                    print("Nth Fibonacci Number:", fibonacci(n - 1))

            except ValueError:
                print("Invalid input. Please enter an integer.")

        elif choice == "3":
            try:
                n = int(input("Enter a number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum from 1 to", n, ":", sum_numbers(n))

            except ValueError:
                print("Invalid input. Please enter an integer.")

        elif choice == "4":
            items = input("Enter list items separated by commas: ").split(",")
            items = [item.strip() for item in items]

            target = input("Enter the item to search: ").strip()

            print("Search Result:", search(items, target))

        elif choice == "5":
            print("Exiting Recursion Toolkit. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
