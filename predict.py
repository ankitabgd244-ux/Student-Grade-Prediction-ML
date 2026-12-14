
import joblib

model = joblib.load("student_grade_model.pkl")

print("===== Student Grade Prediction System =====")

try:
    age = int(input("Enter student age (15-22): "))
    studytime = int(input("Enter study time (1-4): "))
    failures = int(input("Enter past failures: "))
    absences = int(input("Enter number of absences: "))
    g1 = int(input("Enter first period grade (0-20): "))
    g2 = int(input("Enter second period grade (0-20): "))

    if not 15 <= age <= 22:
        raise ValueError("Age must be between 15 and 22.")

    if not 1 <= studytime <= 4:
        raise ValueError("Study time must be between 1 and 4.")

    if failures < 0 or absences < 0:
        raise ValueError("Failures and absences cannot be negative.")

    if not (0 <= g1 <= 20 and 0 <= g2 <= 20):
        raise ValueError("Grades must be between 0 and 20.")

    student = [[age, studytime, failures, absences, g1, g2]]

    prediction = model.predict(student)

    print("\nPredicted Final Grade:", round(prediction[0], 2))

except ValueError as error:
    print("\nInvalid Input:", error)
