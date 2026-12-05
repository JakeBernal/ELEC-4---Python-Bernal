"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P8 - Inheritance and Polymorphism
Date: December 6, 2026
"""


class Person:
    """Parent class representing a person."""

    def __init__(self, name, age):
        # TODO: Initialize common attributes (name, age)
        pass

    def introduce(self):
        # TODO: Print a general introduction
        pass


class Student(Person):
    """Child class inheriting from Person."""

    def __init__(self, name, age, student_id, course):
        # TODO: Call super().__init__(name, age) and set student_id, course
        pass

    def introduce(self):
        # TODO: Override introduce() with student-specific output
        pass


class Teacher(Person):
    """Child class inheriting from Person."""

    def __init__(self, name, age, department, subject):
        # TODO: Call super().__init__(name, age) and set department, subject
        pass

    def introduce(self):
        # TODO: Override introduce() with teacher-specific output
        pass


def main():
    print("Student: Noel Jake Bernal | Section: IV-BSIT A")
    # TODO: Place Person, Student, and Teacher objects in one list,
    #       loop through the list, and call introduce() on each.
    pass


if __name__ == "__main__":
    main()

# ==============================================================================
# HOW THIS PROGRAM SHOWS INHERITANCE AND POLYMORPHISM:
# TODO: Explain in 3-5 sentences how your program shows inheritance and
#       polymorphism.
# ==============================================================================
