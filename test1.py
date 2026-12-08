class student:
    school = "University of Rwanda"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_results(self):
        return self.name, self.marks

    @classmethod
    def get_school(cls):
        return cls.school

    @staticmethod
    def is_passed(marks):
        return marks >= 50

student1 = student("Alice", 75)

print(student1.get_results())
print(student1.get_school())
print(student1.is_passed(75))