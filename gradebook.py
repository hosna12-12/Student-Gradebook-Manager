class Gradebook:
    def __init__(self):
        self.students = {}   # student_id → Student object
        self.courses = {}    # course_code → Course object
        self.grades = {}     # nested dictionary for storing grades
        self.passing_grade = 55

    # Add student
    def add_student(self, student):
        self.students[student.student_id] = student
        print("Student added successfully.")

    # Add course
    def add_course(self, course):
        self.courses[course.course_code] = course
        print("Course added successfully.")

    # Enroll student in course
    def enroll_student(self, student_id, course_code):
        if student_id in self.students and course_code in self.courses:
            self.students[student_id].enroll_course(course_code)
            self.courses[course_code].add_student(student_id)
            print("Student enrolled in course.")
        else:
            print("Student or course not found!")

    # Add assessment to course
    def add_assessment(self, course_code, assessment):
        if course_code in self.courses:
            self.courses[course_code].add_assessment(assessment)
        else:
            print("Course not found!")

    # Record grade
    def record_grade(self, student_id, course_code, assessment_title, score):
        if student_id not in self.grades:
            self.grades[student_id] = {}

        if course_code not in self.grades[student_id]:
            self.grades[student_id][course_code] = {}

        self.grades[student_id][course_code][assessment_title] = score
        print("Grade recorded successfully.")

    # Calculate average
    def calculate_average(self, student_id, course_code):
        if student_id in self.grades and course_code in self.grades[student_id]:
            scores = self.grades[student_id][course_code].values()
            if len(scores) == 0:
                return 0
            return sum(scores) / len(scores)
        return 0

    # Get result (pass/fail)
    def get_result(self, average):
        if average >= self.passing_grade:
            return "Passed"
        return "Failed"

    # Show report
    def show_report(self, student_id):
        if student_id not in self.students:
            print("Student not found!")
            return

        student = self.students[student_id]

        print("\n===== STUDENT REPORT =====")
        print("ID:", student.student_id)
        print("Name:", student.name)
        print("Email:", student.get_email())

        if student_id not in self.grades:
            print("No grades available.")
            return

        for course_code, assessments in self.grades[student_id].items():
            print(f"\nCourse: {course_code}")

            total = 0
            count = 0

            for title, score in assessments.items():
                course = self.courses[course_code]
                assessment = course.find_assessment(title)

                if assessment:
                    percent = assessment.calculate_percentage(score)
                    print(f"{title}: {score}/{assessment.max_score} = {percent:.2f}%")
                    total += percent
                    count += 1

            if count > 0:
                average = total / count
                print("Average:", round(average, 2))
                print("Result:", self.get_result(average))


def search_student(self, keyword):
    found = False

    for student in self.students.values():
        if student.student_id == keyword or student.name.lower() == keyword.lower():
            student.display_info()
            found = True

    if not found:
        print("Student not found.")


def delete_student(self, student_id):
    if student_id in self.students:

        # Remove student from all courses
        for course in self.courses.values():
            if student_id in course.students:
                course.students.remove(student_id)

        # Remove grades
        if student_id in self.grades:
            del self.grades[student_id]

        # Remove student
        del self.students[student_id]

        print("Student deleted successfully.")

    else:
        print("Student not found.")


def update_student_email(self, student_id, new_email):
    if student_id in self.students:
        self.students[student_id].set_email(new_email)
    else:
        print("Student not found.")

def get_letter_grade(self, average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def show_dashboard(self):
    print("\n===== DASHBOARD =====")
    print("Total Students:", len(self.students))
    print("Total Courses:", len(self.courses))