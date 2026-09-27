import csv
import random

students = []

subject = ["maths", "physics", "chemistry", "biology", "computer"]

for i in range(1, 1001):
    roll = i

    marks = {
        "maths": random.randint(50, 100),
        "physics": random.randint(50, 100),
        "chemistry": random.randint(50, 100),
        "biology": random.randint(50, 100),
        "computer": random.randint(50, 100)
    }

    students.append([
        roll,
        marks["maths"],
        marks["physics"],
        marks["chemistry"],
        marks["biology"],
        marks["computer"]
    ])

with open("student_marks.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["roll"] + subject)

    writer.writerows(students)

print("CSV file created successfully!")
