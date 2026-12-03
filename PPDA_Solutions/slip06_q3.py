# Slip 6 - Question 3: Iris: filter, group, clean, export
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=["sepal length", "sepal width", "petal length", "petal width"])
df["species"] = iris.target_names[iris.target]

filtered = df[df["sepal length"] > 5.0].sort_values("petal length")
print("Sepal length > 5.0, sorted by petal length:\n", filtered)

means = df.groupby("species").mean()
print("\nMean of each species:\n", means)

df["sepal_ratio"] = df["sepal length"] / df["sepal width"]
print("\nWith sepal_ratio:\n", df.head())

df = df.drop(columns="sepal_ratio").dropna()
print("\nAfter dropping sepal_ratio and missing rows:", df.shape)

# Iris has no missing values; this still shows the method
df["petal length"] = df["petal length"].fillna(df["petal length"].mean())
df["species"] = df["species"].astype("category")
print("\nData types:\n", df.dtypes)

df.to_csv("iris_modified.csv", index=False)
print("\nSaved iris_modified.csv")
