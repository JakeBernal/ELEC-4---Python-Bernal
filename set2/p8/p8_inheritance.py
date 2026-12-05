
"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P8 - Inheritance and Polymorphism
Date: December 6, 2026
"""


class Person:
    """Parent class representing a person."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")


class Student(Person):
    """Child class inheriting from Person."""

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)

        self.student_id = student_id
        self.course = course

    def introduce(self):
        print("\n--- Student Introduction ---")
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")
        print("Student ID:", self.student_id)
        print("Course:", self.course)


class Teacher(Person):
    """Child class inheriting from Person."""

    def __init__(self, name, age, department, subject):
        super().__init__(name, age)

        self.department = department
        self.subject = subject

    def introduce(self):
        print("\n--- Teacher Introduction ---")
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")
        print("Department:", self.department)
        print("Subject:", self.subject)


def main():
    # print("Student: Noel Jake Bernal | Section: IV-BSIT A")

    person1 = Person("Alex", 25)

    student1 = Student(
        "Noel Jake Bernal",
        21,
        "2026-001",
        "BS Information Technology"
    )

    teacher1 = Teacher(
        "Mr. Santos",
        35,
        "Information Technology",
        "Programming"
    )

    people = [person1, student1, teacher1]

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# ==============================================================================
# HOW THIS PROGRAM SHOWS INHERITANCE AND POLYMORPHISM:
#
# This program demonstrates inheritance because the Student and Teacher
# classes inherit the common attributes and methods of the Person class.
# The super() function is used to initialize the name and age attributes
# from the parent class. It also demonstrates polymorphism because the
# Student and Teacher classes override the introduce() method with their
# own specific implementations. When the program calls introduce() on
# objects in the same list, each object displays its own introduction.
# ==============================================================================
