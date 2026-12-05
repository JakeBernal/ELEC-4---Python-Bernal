"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P5 - Student Information File System
Date: December 6, 2026
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "students.txt")


def load_records():
    """
    Loads existing student records from students.txt using `with open(...)`.
    Returns an empty list if the file does not exist yet.
    """
    records = []
    # TODO: Use try/except FileNotFoundError and `with open(FILE_PATH, "r")`
    #       to read each line (id|name|section|average) into `records`.
    return records


def save_records(records):
    """
    Saves all student records to students.txt (one student per line)
    using `with open(...)`.
    """
    # TODO: Open FILE_PATH in write mode ("w") and write each record on its own line.
    pass


def add_student(records):
    """
    Prompts for student ID, full name, course/section, and general average.
    Validates numeric input with exception handling and saves to file.
    """
    print("\n--- Add Student Record ---")
    # TODO: Get inputs, validate average with try/except ValueError,
    #       append to `records`, and call save_records(records).
    pass


def display_all(records):
    """
    Displays all stored student records.
    """
    print("\n--- All Student Records ---")
    # TODO: Loop through `records` and print each student's details.
    pass


def search_by_id(records):
    """
    Searches for a student record by Student ID.
    """
    print("\n--- Search Student by ID ---")
    # TODO: Prompt for Student ID and display matching record or not-found message.
    pass


def update_student(records):
    """
    Updates an existing student's information and saves changes to students.txt.
    """
    print("\n--- Update Student Record ---")
    # TODO: Find student by ID, update fields (with ValueError handling for average),
    #       and call save_records(records).
    pass


def show_menu():
    print("\n" + "=" * 50)
    print("       STUDENT INFORMATION FILE SYSTEM")
    print("Student: Noel Jake Bernal | Section: IV-BSIT A")
    print("=" * 50)
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Exit")
    print("=" * 50)


def main():
    records = load_records()

    while True:
        show_menu()
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_all(records)
        elif choice == "3":
            search_by_id(records)
        elif choice == "4":
            update_student(records)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
