
"""
Name: Noel Jake Bernal
Section: IV-BSIT A
Activity: P7 - Student Management System with Classes
Date: December 6, 2026
"""


class Subject:
    """Represents an academic subject."""

    def __init__(self, code, title):
        self.code = code
        self.title = title

    def get_info(self):
        return f"{self.code} - {self.title}"


class Student:
    """Represents a student with a private __grade attribute."""

    def __init__(self, student_id, name, subject, grade):
        self.student_id = student_id
        self.name = name
        self.subject = subject
        self.__grade = 0

        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        try:
            new_grade = float(new_grade)

            if 0 <= new_grade <= 100:
                self.__grade = new_grade
            else:
                print("Invalid grade. Grade must be between 0 and 100.")

        except ValueError:
            print("Invalid grade. Please enter a number.")

    def update_info(self, name=None, subject=None, grade=None):
        if name is not None:
            self.name = name

        if subject is not None:
            self.subject = subject

        if grade is not None:
            self.set_grade(grade)

    def display_info(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Subject:", self.subject.get_info())
        print("Grade:", self.get_grade())


class Section:
    """Represents a class section containing multiple Student objects."""

    def __init__(self, section_name, adviser):
        self.section_name = section_name
        self.adviser = adviser
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print("\n" + "=" * 45)
        print("SECTION:", self.section_name)
        print("ADVISER:", self.adviser)
        print("=" * 45)

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()


def main():
    print("Student: Noel Jake Bernal | Section: IV-BSIT A")

    subject = Subject("IT101", "Introduction to Programming")

    section = Section("IV-BSIT A", "Mr. Sample Adviser")

    student1 = Student("2026-001", "Noel Jake Bernal", subject, 95)
    student2 = Student("2026-002", "Juan Dela Cruz", subject, 88)
    student3 = Student("2026-003", "Maria Santos", subject, 91)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Update the information of one student
    student2.update_info(
        name="Juan De Guzman",
        grade=92
    )

    # Display all students
    section.list_students()


if __name__ == "__main__":
    main()
