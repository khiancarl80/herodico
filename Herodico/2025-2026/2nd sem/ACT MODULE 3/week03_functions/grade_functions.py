def calculate_average_khb(grades):
    return sum(grades) / len(grades)


def get_remark_khb(averagegrade_khb):
    if averagegrade_khb >= 90:
        return "Excellent"
    elif averagegrade_khb >= 85:
        return "Very Good"
    elif averagegrade_khb >= 80:
        return "Good"
    elif averagegrade_khb >= 75:
        return "Fair"
    else:
        return "Failed"


grade1_khb = float(input("Enter grade for Subject 1: "))
grade2_khb = float(input("Enter grade for Subject 2: "))
grade3_khb = float(input("Enter grade for Subject 3: "))

average_grade_khb = calculate_average_khb([grade1_khb, grade2_khb, grade3_khb])
remark_khb = get_remark_khb(average_grade_khb)

print("\n----- GRADE PROCESSOR -----")
print("Average Grade:", round(average_grade_khb, 2))
print("Remark:", remark_khb)
