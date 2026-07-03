class Assessment:
    def __init__(self, title, max_score):
        self.title = title
        self.max_score = max_score

    def calculate_percentage(self, score):
        return (score / self.max_score) * 100

    def grade_message(self, score):
        percent = self.calculate_percentage(score)

        if percent >= 80:
            return "Excellent work"
        elif percent >= 50:
            return "Good effort"
        else:
            return "Needs improvement"

    def display_info(self):
        print(f"{self.title} - Max Score: {self.max_score}")


class Quiz(Assessment):
    def display_info(self):
        print(f"Quiz: {self.title} - Max Score: {self.max_score}")

    def grade_message(self, score):
        percent = self.calculate_percentage(score)

        if percent >= 80:
            return "Great quiz result!"
        elif percent >= 50:
            return "Not bad, keep practicing"
        else:
            return "Needs more practice"

class Exam(Assessment):
    def display_info(self):
        print(f"Exam: {self.title} - Max Score: {self.max_score}")

    def grade_message(self, score):
        percent = self.calculate_percentage(score)

        if percent >= 55:
            return "Passed exam"
        else:
            return "Failed exam"

class Project(Assessment):
    def display_info(self):
        print(f"Project: {self.title} - Max Score: {self.max_score}")

    def grade_message(self, score):
        percent = self.calculate_percentage(score)

        if percent >= 85:
            return "Excellent project"
        elif percent >= 50:
            return "Project submitted"
        else:
            return "Project needs improvement"