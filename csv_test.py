
import csv

with open("dataset/student-mat.csv", "r") as file:
    reader = csv.DictReader(file, delimiter=";")
    students = list(reader)

failure_data = {}

for student in students:
    failures = int(student["failures"])
    grade = int(student["G3"])

    if failures not in failure_data:
        failure_data[failures] = []

    failure_data[failures].append(grade)

print("Average Final Grade by Past Failures")

for failures, grades in sorted(failure_data.items()):
    average = sum(grades) / len(grades)

    print(
        "Past Failures:", failures,
        "| Students:", len(grades),
        "| Average Grade:", round(average, 2)
    )
