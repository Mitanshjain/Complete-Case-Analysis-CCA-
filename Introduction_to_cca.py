# Complete Case Analysis (CCA) — a technique for handling missing data.

# What is Complete Case Analysis?
# Complete Case Analysis is the simplest way to handle missing data: you just delete any row that has at least one missing value, 
# keeping only the "complete" rows — rows with no missing data at all.


import pandas as pd

df = pd.read_csv('covid_toy - covid_toy.csv')

print("Before CCA:", df.shape)          # (100, 6)
print("Missing values:\n", df.isna().sum())   # fever has 10 missing

df_cca = df.dropna()

print("After CCA:", df_cca.shape)       # (90, 6) — 10 rows with missing fever removed