import pandas as pd

# Load the student dataset
data = pd.read_csv("dataset/student-mat.csv", sep=";")

# Display first 5 records
print(data.head())
