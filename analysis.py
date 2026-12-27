import os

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

# ---------- 4. New column, sorting and grouping ----------
# A high ratio means a long, thin bill. A low ratio means a short, deep bill.
df["bill_ratio"] = df["bill_length_mm"] / df["bill_depth_mm"]

heaviest = df.sort_values("body_mass_g", ascending=False).head(5)
print("\nTop 5 heaviest penguins:\n", heaviest[["species", "sex", "body_mass_g"]])

by_species = df.groupby("species")[["body_mass_g", "bill_ratio"]].agg(["mean", "count"])
print("\nMean and count by species:\n", by_species.round(2))

# ---------- 5. NumPy ----------
mass = df["body_mass_g"].to_numpy()
heaviest_position = mass.argmax()

print("\nMean mass:", round(mass.mean(), 1))
print("Standard deviation:", round(mass.std(), 1))
print("Maximum:", mass.max(), "at row", heaviest_position)
print("Heaviest penguin:", df.loc[heaviest_position, "species"])

# Label every penguin using a 5000 g threshold
size_label = np.where(mass > 5000, "heavy", "normal")
print("Heavy penguins:", (size_label == "heavy").sum())

# Normalize with broadcasting: the result has mean 0 and standard deviation 1
mass_normalized = (mass - mass.mean()) / mass.std()
print("First 5 normalized masses:", mass_normalized[:5].round(2))

# Pandas divides by n - 1 (sample) and NumPy divides by n (population), so
# Pandas gives 802.0 and NumPy gives 800.8. The gap is small because n is 342.
print("Pandas std:", round(df["body_mass_g"].std(), 1), "NumPy std:", round(mass.std(), 1))

# ---------- 6. Summary table ----------
summary = df.groupby(["species", "sex"])["body_mass_g"].agg(["mean", "max", "count"]).round(1)

os.makedirs("results", exist_ok=True)
summary.to_csv("results/summary.csv")
print("\nSummary saved to results/summary.csv:\n", summary)

# ---------- 7. Z-score column ----------
# How many standard deviations each flipper is above or below the mean
flipper = df["flipper_length_mm"]
df["flipper_zscore"] = (flipper - flipper.mean()) / flipper.std()
print("\nFirst 5 flipper z-scores:\n", df["flipper_zscore"].head())
