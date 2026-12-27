import numpy as np
import pandas as pd

# ---------- 1. Load and inspect ----------
df = pd.read_csv("data/penguins.csv")

print("First rows:\n", df.head())
print("\nShape:", df.shape)
print("\nColumn types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())

# ---------- 2. Clean missing values ----------
# Bill length, bill depth, flipper length and body mass are missing together
# in the same 2 rows. These penguins have no measurements at all, so filling
# them would mean inventing a whole penguin. We drop the 2 rows.
measurements = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
df = df.dropna(subset=measurements)

# sex is missing in 9 of the remaining rows, but their measurements are good.
# We keep the rows and fill sex with "unknown" instead of guessing.
df["sex"] = df["sex"].fillna("unknown")

# Number the rows again from 0, because 2 rows were removed.
df = df.reset_index(drop=True)

print("\nMissing values after cleaning:", df.isna().sum().sum())
print("Shape after cleaning:", df.shape)
