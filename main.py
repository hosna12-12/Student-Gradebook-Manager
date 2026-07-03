from student import Student
from course import Course
from assessment import Quiz, Exam, Project
from gradebook import Gradebook

gb = Gradebook()

while True:
    print("\n===== Student Gradebook Manager =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Course")
    print("4. Enroll Student")
    print("5. Search Student")
    print("6. Delete Student")
    print("7. Add Assessment")
    print("8. Record Grade")
    print("9. Show Student Report")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        student_id = input("Student ID: ")
        name = input("Name: ")
        email = input("Email: ")

        student = Student(student_id, name, email)
        gb.add_student(student)

    elif choice == "2":
        if len(gb.students) == 0:
            print("No students found.")
        else:
            for student in gb.students.values():
                student.display_info()

    elif choice == "3":
        course_code = input("Course Code: ")
        course_name = input("Course Name: ")

        course = Course(course_code, course_name)
        gb.add_course(course)

    elif choice == "4":
        student_id = input("Student ID: ")
        course_code = input("Course Code: ")

        gb.enroll_student(student_id, course_code)

    elif choice == "5":
        keyword = input("Enter Student ID or Name: ")
        gb.search_student(keyword)

    elif choice == "6":
        student_id = input("Student ID: ")
        gb.delete_student(student_id)

    elif choice == "7":
        course_code = input("Course Code: ")

        print("\nAssessment Type")
        print("1. Quiz")
        print("2. Exam")
        print("3. Project")

        assessment_type = input("Choose type: ")

        title = input("Assessment Title: ")
        max_score = float(input("Maximum Score: "))

        if assessment_type == "1":
            assessment = Quiz(title, max_score)
        elif assessment_type == "2":
            assessment = Exam(title, max_score)
        elif assessment_type == "3":
            assessment = Project(title, max_score)
        else:
            print("Invalid assessment type.")
            continue

        gb.add_assessment(course_code, assessment)

    elif choice == "8":
        student_id = input("Student ID: ")
        course_code = input("Course Code: ")
        assessment_title = input("Assessment Title: ")
        score = float(input("Score: "))

        gb.record_grade(student_id, course_code, assessment_title, score)

    elif choice == "9":
        student_id = input("Student ID: ")
        gb.show_report(student_id)

    elif choice == "0":
        print("Thank you for using Student Gradebook Manager!")
        break

    else:
        print("Invalid choice. Please try again.")