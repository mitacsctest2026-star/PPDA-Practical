# Slip 18 - Question 3: Discretization of Student_bucketing.csv
import os
import pandas as pd

URL = ("https://raw.githubusercontent.com/TrainingByPackt/Data-Science-with-Python/"
       "master/Chapter01/Data/Student_bucketing.csv")   # raw link, not the /blob/ page
source = "Student_bucketing.csv" if os.path.exists("Student_bucketing.csv") else URL
df = pd.read_csv(source)
print("First five rows:\n", df.head())

labels = ["Poor", "Below_average", "Average", "Above_average", "Excellent"]
df["bucket"] = pd.cut(df["marks"], bins=5, labels=labels)
print("\nTop 10 rows after bucketing:\n", df.head(10))
print("\nStudents per bucket:\n", df["bucket"].value_counts(sort=False))
