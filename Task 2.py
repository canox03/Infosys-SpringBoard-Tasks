def analyze_students(students):
    result = {}
    topper = None
    highest_avg = float("-inf")

    for name, marks in students:
        avg = round(sum(marks) / len(marks), 2)

        # Classification
        if avg >= 85:
            status = "Distinction"
        elif avg >= 50:
            status = "Pass"
        else:
            status = "Fail"

        result[name] = {
            "average": avg,
            "status": status
        }

        # Track topper
        if avg > highest_avg:
            highest_avg = avg
            topper = name

    return result, topper


# ---------------- Example Usage ----------------

students = [
    ("Ajay", [78, 85, 90]),
    ("Kumar", [65, 70, 60]),
    ("Rahul", [88, 92, 95])
]

analysis, topper = analyze_students(students)

print("Student Performance:")
for student, details in analysis.items():
    print(student, details)

print("\nTopper:", topper)
