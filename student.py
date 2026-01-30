class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def is_passed(self):
        return self.marks >= 50

    def display(self):
        print(f"Name: {self.name}\nAge: {self.age}\nMarks: {self.marks}")

