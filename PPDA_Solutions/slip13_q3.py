# Slip 13 - Question 3: Missing values and One-Hot encoding
import os
import numpy as np
import pandas as pd

# Create Data.csv if it is not already present
if not os.path.exists("Data.csv"):
    with open("Data.csv", "w") as f:
        f.write("""Country,Age,Salary,Purchased
France,44,72000,No
Spain,27,48000,Yes
Germany,30,54000,No
Spain,38,61000,No
Germany,40,,Yes
France,35,58000,Yes
Spain,,52000,No
France,48,79000,Yes
Germany,50,83000,No
France,37,67000,Yes
""")

df = pd.read_csv("Data.csv")
print("Dataset:\n", df)

print("\nDescribe:\n", df.describe(include="all"))
print("\nShape:", df.shape)
print("\nFirst 3 rows:\n", df.head(3))

raw = df.copy()   # keep original so each method starts with missing values

# b) and c) remove columns / rows that contain missing values
print("\nColumns with missing values removed:\n", raw.dropna(axis=1))
print("\nRows with missing values removed:\n", raw.dropna(axis=0))

# d) replace manually
print("\nManual replacement (Age=35, Salary=60000):\n", raw.fillna({"Age": 35, "Salary": 60000}))

# e) backward fill and forward fill
print("\nbfill:\n", raw.bfill())
print("\nffill:\n", raw.ffill())

# a) replace with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
print("\nMissing values replaced with mean:\n", df)

from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder()
arr = enc.fit_transform(df[["Country"]]).toarray().astype(int)
onehot = pd.DataFrame(arr, columns=enc.get_feature_names_out(["Country"]), index=df.index)
df = pd.concat([onehot, df.drop(columns="Country")], axis=1)
print("\nAfter One-Hot encoding on Country:\n", df)
