class Student:
    def __init__(self, apd_id, apd_name, apd_course):
        self.apd_id = apd_id
        self.apd_name = apd_name
        self.apd_course = apd_course

    def display_info(self):
        print(self.apd_id, self.apd_name, self.apd_course)


student1 = Student("2026-001", "APD", "BSIS")
student1.display_info()