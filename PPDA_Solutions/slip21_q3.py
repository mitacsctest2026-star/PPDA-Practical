# Slip 21 - Question 3: Iris: view, summarise, rename, export
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=["sepal length", "sepal width", "petal length", "petal width"])
df["species"] = iris.target_names[iris.target]

print("1. First 10 rows:\n", df.head(10))
print("\n2. Summary statistics:\n", df.describe())
print("\n3. Data types:\n", df.dtypes)
df.columns = df.columns.str.replace(" ", "_")
print("\n4. Sepal columns:\n", df[["sepal_length", "sepal_width"]])
df.to_csv("iris_modified.csv", index=False)
print("\n5. Saved iris_modified.csv")
