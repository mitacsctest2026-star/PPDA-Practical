# Slip 25 - Question 2: Own CSV dataset: RN, Name, Percentage
import pandas as pd

pd.DataFrame({
    "RN": [1, 2, 3, 4, 5, 6],
    "Name": ["Amit", "Neha", "Ravi", "Priya", "Sagar", "Pooja"],
    "Percentage": [72.5, 88.0, 64.3, 91.2, 55.8, 79.4],
}).to_csv("student_data.csv", index=False)

df = pd.read_csv("student_data.csv")
print("First 5 rows:\n", df.head())
print("\nSummary statistics:\n", df.describe())
print("\nData types:\n", df.dtypes)
