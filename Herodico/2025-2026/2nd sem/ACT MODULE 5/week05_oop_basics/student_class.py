class Student_khb:
    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
    
    def display_student_khb(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)

student1_khb = Student_khb("Maria", "2023-001", "BSIS")
student1_khb.display_student_khb()
