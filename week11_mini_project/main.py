from student import Student
from file_handler import save_student, view_students


def add_apd_student():

    apd_id = input("0022: ")
    apd_name = input("arjay: ")
    apd_course = input("bsis: ")

    apd_student = Student(apd_id, apd_name, apd_course)

    save_student(apd_student)

    print("Student added successfully")


def search_apd_student():

    apd_search_id = input("Enter Student ID to search: ")

    try:

        with open("students.txt", "r") as apd_file:

            for apd_line in apd_file:

                apd_id, apd_name, apd_course = apd_line.strip().split(",")

                if apd_id == apd_search_id:

                    print("Student Found:")
                    print(apd_id, apd_name, apd_course)

                    return

            print("Student not found")

    except FileNotFoundError:

        print("No records available")


while True:

    print("\nSTUDENT INFORMATION SYSTEM")
    print("1 Add Student")
    print("2 View Students")
    print("3 Search Student")
    print("4 Exit")

    apd_choice = input("Enter choice: ")

    if apd_choice == "1":

        add_apd_student()

    elif apd_choice == "2":

        view_students()

    elif apd_choice == "3":

        search_apd_student()

    elif apd_choice == "4":

        break

    else:

        print("Invalid choice")