"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P6 - Recursion Toolkit
Date: December 6, 2026
"""


# Base case: TODO - describe base case
# Recursive call: TODO - describe recursive call
def factorial(n):
    # TODO: Implement recursive factorial (no loops allowed)
    pass


# Base case: TODO - describe base case
# Recursive call: TODO - describe recursive call
def fibonacci(n):
    # TODO: Implement recursive Fibonacci (no loops allowed)
    pass


# Base case: TODO - describe base case
# Recursive call: TODO - describe recursive call
def sum_numbers(n):
    # TODO: Implement recursive sum from 1 to n (no loops allowed)
    pass


# Base case: TODO - describe base case
# Recursive call: TODO - describe recursive call
def search(items, target):
    # TODO: Implement recursive list search returning True/False (no loops allowed)
    pass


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
            # TODO: Get n from user and print factorial(n)
            pass
        elif choice == "2":
            # TODO: Get n from user, display first n terms, and print nth Fibonacci number
            pass
        elif choice == "3":
            # TODO: Get n from user and print sum_numbers(n)
            pass
        elif choice == "4":
            # TODO: Get list items and target from user, then print search(items, target)
            pass
        elif choice == "5":
            print("Exiting Recursion Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
