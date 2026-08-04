# Student Management System

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully")

    def search_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student not found")

    def delete_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully")
                return
        print("Student not found")

    def display_all(self):
        if len(self.students) == 0:
            print("No students available")
        else:
            for student in self.students:
                student.display()


# Main Program

if __name__ == "__main__":

    system = StudentManagement()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter student name: ")
            roll_no = int(input("Enter roll number: "))
            marks = int(input("Enter marks: "))

            student = Student(name, roll_no, marks)
            system.add_student(student)

        elif choice == 2:
            roll_no = int(input("Enter roll number: "))
            system.search_student(roll_no)

        elif choice == 3:
            roll_no = int(input("Enter roll number: "))
            system.delete_student(roll_no)

        elif choice == 4:
            system.display_all()

        elif choice == 5:
            print("Thank you!")
            break

        else:
            print("Invalid choice")