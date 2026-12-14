
import joblib

# Load the saved model
model = joblib.load("student_grade_model.pkl")

print("Model Loaded Successfully!")

# Test prediction with one student
student = [[18, 2, 0, 6, 5, 6]]

prediction = model.predict(student)

print("Predicted Final Grade:", round(prediction[0], 2))
