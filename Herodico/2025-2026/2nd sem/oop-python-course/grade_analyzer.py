student_name_khb = input("Enter student name: ")

grade1_khb = float(input("Enter grade for Subject 1: "))
grade2_khb = float(input("Enter grade for Subject 2: "))
grade3_khb = float(input("Enter grade for Subject 3: "))

average_grade_khb = (grade1_khb + grade2_khb + grade3_khb) / 3

if average_grade_khb >= 90:
    remark_khb = "Excellent"
elif average_grade_khb >= 85:
    remark_khb = "Very Good"
elif average_grade_khb >= 80:
    remark_khb = "Good"
elif average_grade_khb >= 75:
    remark_khb = "Fair"
else:
    remark_khb = "Failed"

print("\n----- STUDENT GRADE ANALYZER -----")
print("Student Name:", student_name_khb)
print("Average Grade:", round(average_grade_khb, 2))
print("Remark:", remark_khb)
