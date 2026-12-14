
import csv

# Read the dataset
with open("dataset/student-mat.csv", "r") as file:
    reader = csv.DictReader(file, delimiter=";")
    students = list(reader)

# Prepare input features (X)
X = []

# Prepare target values (y)
y = []

for student in students:

    features = [
        int(student["age"]),
        int(student["studytime"]),
        int(student["failures"]),
        int(student["absences"]),
        int(student["G1"]),
        int(student["G2"])
    ]

    X.append(features)

    y.append(int(student["G3"]))

# Display the prepared data
print("Total Students:", len(X))
print("Total Features:", len(X[0]))
print("First Student Features:", X[0])
print("First Student Final Grade:", y[0])

from sklearn.model_selection import train_test_split

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Students:", len(X_train))
print("Testing Students:", len(X_test))

print("Training Target Values:", len(y_train))
print("Testing Target Values:", len(y_test))


from sklearn.linear_model import LinearRegression

# Create the Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

print("Linear Regression Model Trained Successfully!")


# Predict final grades
y_pred = model.predict(X_test)

print("\nPredicted Grades vs Actual Grades")

for i in range(10):
    print(
        "Predicted Grade:", round(y_pred[i], 2),
        "| Actual Grade:", y_test[i]
    )


from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5

r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation Results")

print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 2))


from sklearn.tree import DecisionTreeRegressor

# Create Decision Tree model
tree_model = DecisionTreeRegressor(random_state=42)

# Train the model
tree_model.fit(X_train, y_train)

print("\nDecision Tree Model Trained Successfully!")

# Make predictions
tree_predictions = tree_model.predict(X_test)

# Evaluate the model
tree_mae = mean_absolute_error(y_test, tree_predictions)
tree_mse = mean_squared_error(y_test, tree_predictions)
tree_rmse = tree_mse ** 0.5
tree_r2 = r2_score(y_test, tree_predictions)

print("\nDecision Tree Evaluation Results")
print("MAE:", round(tree_mae, 2))
print("RMSE:", round(tree_rmse, 2))
print("R2 Score:", round(tree_r2, 2))


import joblib

# Save the trained Decision Tree model
joblib.dump(tree_model, "student_grade_model.pkl")

print("\nDecision Tree Model Saved Successfully!")
