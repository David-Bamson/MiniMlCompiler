import random
import csv

random.seed(42)


with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["attendance", "reading_hours", "performance"])

    for _ in range(500):
        attendance = random.randint(30, 100)
        reading_hours = random.randint(0, 15)

        score = (attendance * 0.6) + (reading_hours * 4)
        score += random.uniform(-10, 10)

        performance = "Pass" if score >= 55 else "Fail"
        writer.writerow([attendance, reading_hours, performance])
    print("Students.csv created with 500 rows")