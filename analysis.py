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

# ---------- 3. Select and filter ----------
# loc selects by label (the end label is included)
print("\nloc:\n", df.loc[0:4, ["species", "island", "body_mass_g"]])

# iloc selects by position (the end position is not included)
print("\niloc:\n", df.iloc[0:5, 0:3])

# Gentoo penguins heavier than 5000 g
heavy_gentoo = df[(df["species"] == "Gentoo") & (df["body_mass_g"] > 5000)]
print("\nGentoo penguins above 5000 g:", len(heavy_gentoo))
