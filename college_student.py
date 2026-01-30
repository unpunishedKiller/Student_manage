from student import Student
class CollegeStudent(Student):
    def __init__(self, name, age, marks, course):
        super().__init__(name, age, marks)
        self.course = course

    def display(self):
        super().display()
        print(f"Course : {self.course}")
        print(f"Status: ", "Pass" if self.marks > 0 else "Fail")


