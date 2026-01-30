from college_student import CollegeStudent
students = []

def add_student():
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    marks = int(input("Enter Student Marks: "))
    course = input("Enter Course Name: ")

    student = CollegeStudent(name, age, marks, course)
    students.append(student)
    print("Student Added Successfully")

def view_students():
    if not students:
        print("No students found.")
        return
    for i, s in enumerate(students, 1):
        print(f"\nStudents {i}")
        print("---------------------")
        s.display()

def menu():
    while True:
        print("\n========= STUDENT MANAGEMENT SYSTEM")
        print("1. Add Students")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

menu()