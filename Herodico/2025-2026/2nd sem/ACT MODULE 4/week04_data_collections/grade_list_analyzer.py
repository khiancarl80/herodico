grades_khb = []

for i_khb in range(5):
    grade = float(input(f"Enter grade {i_khb + 1}: "))
    grades_khb.append(grade)

average_grade_khb = sum(grades_khb) / len(grades_khb)
highest_grade_khb = max(grades_khb)
lowest_grade_khb = min(grades_khb)

print("\nAverage Grade:", round(average_grade_khb, 2))
print("Highest Grade:", highest_grade_khb)
print("Lowest Grade:", lowest_grade_khb)
