import json
import os

FILE_NAME = "students.json"


# ==========================
# Load Students
# ==========================
def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


# ==========================
# Save Students
# ==========================
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# ==========================
# Grade Calculator
# ==========================
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


# ==========================
# Add Student
# ==========================
def add_student(students):
    print("\n----- Add Student -----")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student.get("roll") == roll:
            print("Roll Number already exists!")
            return

    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Invalid Age!")
        return

    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter Subject {i} Marks: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter valid marks.")

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    save_students(students)

    print("\nStudent Added Successfully!")


# ==========================
# View Students
# ==========================
def view_students(students):

    print("\n========== STUDENT RECORDS ==========")

    if not students:
        print("No Records Found.")
        return

    print("-" * 80)

    print("{:<10}{:<20}{:<8}{:<10}{:<12}{:<10}".format(
        "Roll", "Name", "Age", "Total", "%", "Grade"
    ))

    print("-" * 80)

    for student in students:

        print("{:<10}{:<20}{:<8}{:<10}{:<12.2f}{:<10}".format(
            student.get("roll", "N/A"),
            student.get("name", "N/A"),
            student.get("age", "N/A"),
            student.get("total", 0),
            student.get("percentage", 0.0),
            student.get("grade", "N/A")
        ))


# ==========================
# Search Student
# ==========================
def search_student(students):

    roll = input("Enter Roll Number: ")

    for student in students:

        if student.get("roll") == roll:

            print("\nStudent Found\n")

            print("Roll Number :", student.get("roll"))
            print("Name        :", student.get("name"))
            print("Age         :", student.get("age"))
            print("Marks       :", student.get("marks"))
            print("Total       :", student.get("total"))
            print("Percentage  :", student.get("percentage"))
            print("Grade       :", student.get("grade"))

            return

    print("Student Not Found.")


# ==========================
# Update Student
# ==========================
def update_student(students):

    roll = input("Enter Roll Number: ")

    for student in students:

        if student.get("roll") == roll:

            print("\nUpdate Student Details")

            student["name"] = input("Enter New Name: ")

            try:
                student["age"] = int(input("Enter New Age: "))
            except ValueError:
                print("Invalid Age.")
                return

            marks = []

            for i in range(1, 6):

                while True:
                    try:
                        mark = float(input(f"Subject {i} Marks: "))
                        if 0 <= mark <= 100:
                            marks.append(mark)
                            break
                        else:
                            print("Marks must be between 0 and 100.")
                    except ValueError:
                        print("Invalid Input.")

            student["marks"] = marks
            student["total"] = sum(marks)
            student["percentage"] = student["total"] / 5
            student["grade"] = calculate_grade(student["percentage"])

            save_students(students)

            print("\nStudent Updated Successfully.")
            return

    print("Student Not Found.")


# ==========================
# Delete Student
# ==========================
def delete_student(students):

    roll = input("Enter Roll Number: ")

    for student in students:

        if student.get("roll") == roll:

            students.remove(student)

            save_students(students)

            print("Student Deleted Successfully.")

            return

    print("Student Not Found.")


# ==========================
# Main Menu
# ==========================
def menu():

    students = load_students()

    while True:

        print("\n","=" * 45)
        print("     STUDENT MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("=" * 45)

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("\nThank You!")
            break

        else:
            print("Invalid Choice!")


# ==========================
# Start Program
# ==========================
if __name__ == "__main__":
    menu()