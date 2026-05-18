def save_student(apd_student):

    with open("students.txt", "a") as apd_file:

        apd_file.write(
            apd_student.apd_id + "," +
            apd_student.apd_name + "," +
            apd_student.apd_course + "\n"
        )


def view_students():

    try:

        with open("students.txt", "r") as apd_file:

            for apd_line in apd_file:

                apd_id, apd_name, apd_course = apd_line.strip().split(",")

                print(apd_id, apd_name, apd_course)

    except FileNotFoundError:

        print("No records found.")