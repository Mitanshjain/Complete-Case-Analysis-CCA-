# Complete Case Analysis (CCA) — Explained with DS Job & Titanic Datasets

## 🧩 What is Complete Case Analysis?

**Complete Case Analysis (CCA)** is the simplest technique for handling missing data: you **delete every row that has at least one missing value** in the columns you care about, keeping only the "complete" rows.

```python
df.dropna()
```

No imputing, no guessing, no filling in values — just remove the incomplete rows and work with what's left.

## Why Would We Ever Do This?

When missing data is a **small amount**, dropping those few incomplete rows costs you almost nothing — and it avoids the risk imputation carries, since imputation fills in an *estimated* value, not something actually observed. CCA keeps every remaining value 100% real.

## Simple Analogy

Imagine a class survey where a few students skipped one question. If only a handful skipped it, you can safely ignore those few responses and still get a fair picture of the class. But if half the class skipped it, throwing out half your responses would badly distort your results.

---

## ✅ When Is CCA Safe to Use?

| Condition | Safe for CCA? |
|---|---|
| Missing data is a **small percentage** (typically under ~5%) | ✅ Yes |
| Missing values are **random** — no pattern to why they're missing | ✅ Yes |
| Missing data is a **large percentage** (10%+) | ❌ No — too much data lost |
| Missingness has a **pattern** (e.g. certain groups skip a field) | ❌ No — introduces bias |

---

## 📁 The Datasets

### `dsjob.csv` (2129 rows) — our main worked example

| Column | % Missing |
|---|---|
| `company_type` | 29.8% |
| `company_size` | 29.2% |
| `gender` | 23.9% |
| `major_discipline` | 14.7% |
| `education_level` | 2.4% |
| `last_new_job` | 1.9% |
| `enrolled_university` | 1.5% |
| `experience` | 0.2% |
| All other columns | 0% |

### `titanic.csv` (418 rows) — for comparison

| Column | % Missing |
|---|---|
| `Cabin` | 78.2% |
| `Age` | 20.6% |
| `Fare` | 0.2% |
| All other columns | 0% |

---

## 🛠️ The CCA Workflow, Explained (Using the `dsjob.csv` Code)

### Step 1 — Check the missing percentage per column
```python
df.isna().mean() * 100
```
`isna()` marks each cell `True`/`False` (missing/not missing). Since `True`=1 and `False`=0, `.mean()` gives the **fraction** missing, and multiplying by 100 turns it into a percentage.

### Step 2 — Find the "safe" columns for CCA
```python
cols = [var for var in df.columns if df[var].isnull().mean() < 0.05 and df[var].isnull().mean() > 0]
```
This scans every column and keeps only the ones with **more than 0% but less than 5%** missing.

Applied to `dsjob.csv`, this returns:
```python
cols = ['enrolled_university', 'education_level', 'experience', 'last_new_job']
```
Notice that `company_type` (29.8%), `company_size` (29.2%), `gender` (23.9%), and `major_discipline` (14.7%) are **correctly excluded** — they're missing far too much to safely drop rows over.

### Step 3 — Check how much data would survive CCA
```python
len(df[cols].dropna()) / len(df)
```
- `len(df[cols].dropna())` → counts how many rows remain after dropping any row with a missing value in the 4 safe columns
- Dividing by `len(df)` → gives the **fraction of original data retained**

On `dsjob.csv`:
```
2018 / 2129 = 0.9479   →  ~94.8% of rows retained
```
This confirms CCA is a safe choice here — you'd only lose about 5% of your data.

### Step 4 — Apply CCA and compare shapes
```python
new_df = df[cols].dropna()
df.shape, new_df.shape
```
```
Original: (2129, 13)
After CCA: (2018, 4)
```
Note that `new_df` only has the **4 safe columns**, not all 13 — since `df[cols]` selected just those columns before dropping. The row count shrank from 2129 → 2018, matching the ~94.8% figure from Step 3.

### Step 5 — Visually confirm the distribution didn't change (Sanity Check)
```python
df['experience'].hist(bins=50, density=True, color='red')
new_df['experience'].hist(bins=50, density=True, alpha=0.8, color='green')
```
This overlays two histograms of the `experience` column:
- **Red** → the original distribution (before CCA)
- **Green** (semi-transparent) → the distribution after CCA

**Why this matters:** If CCA is safe, the two histograms should look nearly identical — meaning dropping those rows didn't change the overall shape/pattern of the data. If the green histogram looked noticeably different from the red one, that would be a warning sign that the missing values weren't random, and CCA might be introducing bias.

---

## Comparing the Two Datasets

| | `dsjob.csv` | `titanic.csv` |
|---|---|---|
| Columns in the safe 0-5% range | `enrolled_university`, `education_level`, `experience`, `last_new_job` | `Fare` only |
| Columns too heavily missing for CCA | `company_type`, `company_size`, `gender`, `major_discipline` | `Age` (20.6%), `Cabin` (78.2%) |
| Data retained if CCA applied to safe columns | ~94.8% | Very close to 100% (Fare is missing <1%) |

This is a useful side-by-side: `dsjob.csv` shows CCA working well on *some* columns while clearly being the wrong choice for others in the *same* dataset — you don't have to apply CCA to an entire dataset uniformly, just to the columns where it's actually safe.

---

## ⚠️ The Big Risk of CCA — Bias

Even when the missing percentage looks small, always ask: **why** is the data missing?

- If `experience` is missing **randomly** across applicants → dropping those rows is relatively safe
- If `experience` is missing specifically because **less experienced applicants skip that field** → dropping those rows removes a specific group disproportionately, biasing your dataset toward more experienced applicants

This is exactly why Step 5 (the histogram overlay) matters — it's a quick visual gut-check that the "safe" columns really are missing at random, not in a pattern.

---

## Advantages & Disadvantages

| ✅ Advantages | ❌ Disadvantages |
|---|---|
| Extremely simple — a few lines of code | Can lose a lot of data if applied to heavily-missing columns |
| No assumptions/guessing — all remaining values are real, observed data | Can introduce bias if missingness isn't random |
| Works well when missing data is minimal and random | Wasteful — dropping full rows can discard otherwise good data in other columns |

## How CCA Compares to Imputation (`SimpleImputer`)

| | Complete Case Analysis | SimpleImputer |
|---|---|---|
| What it does | Deletes rows with missing values | Fills missing values with mean/median/most_frequent |
| Data loss | Yes — entire rows removed | No — no rows lost |
| Risk | Bias if missingness isn't random | Slight distortion of the true distribution, but no data loss |
| Best for | Small amount of randomly missing data (`experience`, `Fare`) | Heavily-missing columns (`company_type`, `Cabin`, `Age`) |

## One-Line Summary

> **Complete Case Analysis is the simplest way to handle missing data — drop incomplete rows — but it's only safe for columns with a small (under ~5%), random amount of missingness. Always check how much data you'd retain and visually confirm the distribution stays consistent before trusting the result; for heavily-missing columns, imputation is the safer choice.**