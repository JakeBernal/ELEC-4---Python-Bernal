"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P7 - Student Management System with Classes
Date: December 6, 2026
"""


class Subject:
    """Represents an academic subject."""

    def __init__(self, code, title):
        # TODO: Initialize subject attributes (code, title)
        pass

    def get_info(self):
        # TODO: Return formatted subject info
        pass


class Student:
    """Represents a student with a private __grade attribute."""

    def __init__(self, student_id, name, subject, grade):
        # TODO: Initialize attributes and use set_grade(grade) for validation
        pass

    def get_grade(self):
        # TODO: Return the private __grade attribute
        pass

    def set_grade(self, new_grade):
        # TODO: Validate new_grade (0-100) and reject invalid values
        pass

    def update_info(self, name=None, subject=None, grade=None):
        # TODO: Update student's name, subject, and/or grade
        pass

    def display_info(self):
        # TODO: Print the student's details
        pass


class Section:
    """Represents a class section containing multiple Student objects."""

    def __init__(self, section_name, adviser):
        # TODO: Initialize section_name, adviser, and an empty students list
        pass

    def add_student(self, student):
        # TODO: Add a Student object to the section
        pass

    def list_students(self):
        # TODO: Print section details and list all students
        pass


def main():
    print("Student: Noel Jake Bernal | Section: IV-BSIT A")
    # TODO: Create Subject and Section objects,
    #       create at least 3 Student objects, update 1 of them, and display all.
    pass


if __name__ == "__main__":
    main()
