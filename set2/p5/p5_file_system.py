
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
    Loads existing student records from students.txt.
    Returns an empty list if the file does not exist yet.
    """
    records = []

    try:
        with open(FILE_PATH, "r") as file:
            for line in file:
                line = line.strip()

                if line:
                    records.append(line.split("|"))

    except FileNotFoundError:
        pass

    return records


def save_records(records):
    """
    Saves all student records to students.txt.
    """
    with open(FILE_PATH, "w") as file:
        for record in records:
            file.write("|".join(record) + "\n")


def add_student(records):
    """
    Adds a new student record and saves it to the file.
    """
    print("\n--- Add Student Record ---")

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Full Name: ").strip()
    section = input("Enter Course/Section: ").strip()

    try:
        average = float(input("Enter General Average: "))

    except ValueError:
        print("Invalid average. Please enter a number.")
        return

    record = [student_id, name, section, str(average)]

    records.append(record)
    save_records(records)

    print("Student record added successfully!")


def display_all(records):
    """
    Displays all stored student records.
    """
    print("\n--- All Student Records ---")

    if not records:
        print("No student records found.")
        return

    for record in records:
        print("\nStudent ID:", record[0])
        print("Full Name:", record[1])
        print("Course/Section:", record[2])
        print("General Average:", record[3])


def search_by_id(records):
    """
    Searches for a student record by Student ID.
    """
    print("\n--- Search Student by ID ---")

    student_id = input("Enter Student ID to search: ").strip()

    for record in records:
        if record[0] == student_id:
            print("\nStudent Found!")
            print("Student ID:", record[0])
            print("Full Name:", record[1])
            print("Course/Section:", record[2])
            print("General Average:", record[3])
            return

    print("Student ID not found.")


def update_student(records):
    """
    Updates an existing student's information.
    """
    print("\n--- Update Student Record ---")

    student_id = input("Enter Student ID to update: ").strip()

    for record in records:
        if record[0] == student_id:

            print("\nStudent Found!")
            print("Leave a field blank to keep the current value.")

            new_name = input("Enter New Full Name: ").strip()
            new_section = input("Enter New Course/Section: ").strip()
            new_average = input("Enter New General Average: ").strip()

            if new_name:
                record[1] = new_name

            if new_section:
                record[2] = new_section

            if new_average:
                try:
                    average = float(new_average)
                    record[3] = str(average)

                except ValueError:
                    print("Invalid average. Update cancelled.")
                    return

            save_records(records)

            print("Student record updated successfully!")
            return

    print("Student ID not found.")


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
