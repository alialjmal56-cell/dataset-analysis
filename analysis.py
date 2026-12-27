import numpy as np
import pandas as pd

# ---------- 1. Load and inspect ----------
df = pd.read_csv("data/penguins.csv")

print("First rows:\n", df.head())
print("\nShape:", df.shape)
print("\nColumn types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())
