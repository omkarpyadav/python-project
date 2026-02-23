class University:
    def university_details(self):
        print("This is a University")

class Student(University):
    def student_details(self):
        print("Student studies in the University")

class Teacher(University):
    def teacher_details(self):
        print("Teacher works in the University")

# Create objects
s = Student()
t = Teacher()

# Access parent class method
s.university_details()
s.student_details()

t.university_details()
t.teacher_details()
