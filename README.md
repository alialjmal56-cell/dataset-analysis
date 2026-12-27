# Palmer Penguins Analysis

A small analysis of penguin body measurements with Pandas and NumPy.

## Dataset

Palmer Penguins: 344 penguins of three species, measured in 2007 to 2009 near Palmer Station, Antarctica.

Source: https://datahub.io/commons/palmer-penguins (license CC0)

## How to run

```
git clone https://github.com/alialjmal56-cell/dataset-analysis.git
cd dataset-analysis
pip install pandas numpy
python analysis.py
```

## Findings

Gentoo is the heaviest species, with a mean body mass of 5076 g. Adelie (3701 g) and Chinstrap (3733 g) weigh almost the same. All 61 penguins above 5000 g are Gentoo. Adelie and Chinstrap are easier to tell apart by bill shape: the mean bill ratio is 2.12 for Adelie and 2.65 for Chinstrap.

## Results

`results/summary.csv` shows the mean, maximum and count of body mass for each species and sex. Males are heavier than females on average in all three species, and male Gentoo penguins are the heaviest group (mean 5484.8 g). The `flipper_zscore` column shows how far each flipper length is from the overall mean: a positive value is longer than average and a negative value is shorter.

The z-score has no unit, so it can be compared with the z-score of another column, such as body mass.

## Limitations

The species are not equally represented: there are only 68 Chinstrap penguins, compared with 151 Adelie and 123 Gentoo.

Edited on GitHub
