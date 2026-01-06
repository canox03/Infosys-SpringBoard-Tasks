from collections import defaultdict
from datetime import datetime

attendance = [
    ("Ajay", "2026-01-01", "Present"),
    ("Ajay", "2026-01-02", "Absent"),
    ("Rahul", "2026-01-01", "Present"),
    ("Rahul", "2026-01-02", "Present"),
    ("Rahul", "2026-01-03", "Present"),
]

# -------------------- Data Preparation --------------------

records = defaultdict(list)

for name, date, status in attendance:
    records[name].append((datetime.strptime(date, "%Y-%m-%d"), status))

# Sort records by date for each student
for name in records:
    records[name].sort()


# -------------------- 1️⃣ Attendance Percentage --------------------

attendance_percentage = {}

for name, logs in records.items():
    total_days = len(logs)
    present_days = sum(1 for _, status in logs if status == "Present")
    percentage = (present_days / total_days) * 100
    attendance_percentage[name] = percentage

print("Attendance Percentage:")
for name, percent in attendance_percentage.items():
    print(f"{name}: {percent:.2f}%")


# -------------------- 2️⃣ Students Below 75% --------------------

low_attendance = [name for name, percent in attendance_percentage.items() if percent < 75]

print("\nStudents with attendance < 75%:")
print(low_attendance)


# -------------------- 3️⃣ Longest Present Streak --------------------

def longest_present_streak(logs):
    max_streak = 0
    current_streak = 0

    for _, status in logs:
        if status == "Present":
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 0

    return max_streak


streaks = {}

for name, logs in records.items():
    streaks[name] = longest_present_streak(logs)

print("\nLongest Present Streak per Student:")
for name, streak in streaks.items():
    print(f"{name}: {streak} days")
