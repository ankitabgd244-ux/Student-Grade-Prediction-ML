# Student Grade Prediction Using Machine Learning

## Project Description

The Student Grade Prediction System is a Machine Learning project that predicts a student's final academic grade based on previous academic performance and other student-related factors.

The system uses a Decision Tree Regression model trained on the UCI Student Performance dataset.

It accepts student details such as age, study time, past failures, absences, and previous exam grades to predict the final grade (G3).

## Dataset

- **Source:** UCI Machine Learning Repository
- **Dataset:** Student Performance Dataset
- **File:** student-mat.csv
- **Total Records:** 395 students
- **Target Variable:** G3 (Final Grade)
- **Grade Range:** 0 to 20

## Input Features

The model uses the following six input features:

1. Age – Student's age.
2. Study Time – Weekly study time category (1–4).
3. Past Failures – Number of previous class failures.
4. Absences – Number of school absences.
5. G1 – First-period grade.
6. G2 – Second-period grade.

## Target Variable

- G3 – Student's final grade (0–20).

## Technologies Used

- Python 3.11
- Machine Learning
- Scikit-learn
- NumPy
- Joblib
- CSV module
- VS Code

## Machine Learning Workflow

1. Load the student dataset using Python's CSV module.
2. Extract input features and target variable.
3. Split the dataset into training and testing sets.
4. Train a Decision Tree Regression model.
5. Predict student final grades.
6. Evaluate the model using MAE, RMSE, and R² score.
7. Save the trained model using Joblib.
8. Load the saved model to predict grades for new students.

## Model Performance

The Decision Tree Regression model was evaluated using a 20% test dataset.

| Evaluation Metric | Result |
|---|---:|
| MAE | 1.05 |
| RMSE | 2.07 |
| R² Score | 0.79 |

The model achieved an R² score of 0.79 on the test dataset.

## How to Run the Project

### 1. Clone or download the project

### 2. Activate the virtual environment

```bash
venv\Scripts\activate

## Project Structure

```text
Student_Grade_Predicition/
│
├── dataset/
│   └── student-mat.csv
│
├── venv/
│
├── csv_test.py
├── ml_test.py
├── joblib_test.py
├── predict.py
├── student_grade_model.pkl
└── README.md
```