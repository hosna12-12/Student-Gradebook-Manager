class Student:
    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.__email = email      # Private attribute (Encapsulation)
        self.courses = []         # List of enrolled courses

    # Getter method
    def get_id(self):
        return self.student_id

    # Getter method
    def get_name(self):
        return self.name

    # Getter method
    def get_email(self):
        return self.__email

    # Setter method
    def set_email(self, email):
        if "@" in email and "." in email:
            self.__email = email
            print("Email updated successfully.")
        else:
            print("Invalid email address!")

    # Enroll the student in a course
    def enroll_course(self, course_code):
        if course_code not in self.courses:
            self.courses.append(course_code)
            print(f"Enrolled in {course_code}.")
        else:
            print("Student is already enrolled in this course.")

    # Display student information
    def display_info(self):
        print("\n----- Student Information -----")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Email:", self.__email)

        if self.courses:
            print("Courses:", ", ".join(self.courses))
        else:
            print("Courses: None")