# Slip 2 - Question 3: Wine quality transformations with Binarizer
import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler, Normalizer, Binarizer

URL = "http://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
# Works offline too: download the file beforehand and keep it in the same folder
source = "winequality-red.csv" if os.path.exists("winequality-red.csv") else URL
df = pd.read_csv(source, sep=";")      # this file is separated by semicolons
print(df.head())
X = df.drop(columns="quality")         # quality is the target, so not transformed
np.set_printoptions(precision=3, suppress=True)

print("\n1. Rescaled (MinMaxScaler, 0 to 1):\n", MinMaxScaler().fit_transform(X)[:5])

std = StandardScaler().fit_transform(X)
print("\n2. Standardized:\n", std[:5])
print("Mean:", std.mean(axis=0).round(2), "\nStd :", std.std(axis=0).round(2))

norm = Normalizer().fit_transform(X)
print("\n3. Normalized (unit norm):\n", norm[:5])
print("Row lengths:", np.linalg.norm(norm, axis=1)[:5])

print("\n4. Binarized (threshold = 0.5):\n", Binarizer(threshold=0.5).fit_transform(X)[:5])
