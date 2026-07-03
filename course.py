class Course:
    def __init__(self, course_code, course_name):
        self.course_code = course_code
        self.course_name = course_name
        self.students = []
        self.assessments = []

    # Add a student to the course
    def add_student(self, student_id):
        if student_id not in self.students:
            self.students.append(student_id)
            print("Student enrolled successfully.")
        else:
            print("Student is already enrolled.")

    # Add an assessment
    def add_assessment(self, assessment):
        self.assessments.append(assessment)
        print("Assessment added successfully.")

    # Find an assessment by title
    def find_assessment(self, title):
        for assessment in self.assessments:
            if assessment.title == title:
                return assessment
        return None

    # Display course information
    def display_info(self):
        print("\n----- Course Information -----")
        print("Course Code:", self.course_code)
        print("Course Name:", self.course_name)
        print("Students:", self.students)

        print("Assessments:")
        if self.assessments:
            for assessment in self.assessments:
                assessment.display_info()
        else:
            print("No assessments added.")