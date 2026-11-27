#data_audit.py
import pandas as pd

FILE_PATH = "data/sales.xlsx"

# Load Excel data
df = pd.read_excel(FILE_PATH)

print("\n========== DATA AUDIT ==========")

# 1. Check duplicate products
print("\n1. DUPLICATE PRODUCT IDS")

duplicate_count = df["product_id"].duplicated().sum()

print("Duplicate product IDs:", duplicate_count)


# 2. Check missing values
print("\n2. MISSING VALUES")

print(df.isnull().sum())


# 3. Check review field counts
review_columns = [
    "user_id",
    "user_name",
    "review_id",
    "review_title",
    "review_content"
]

print("\n3. REVIEW FIELD COUNTS")

for column in review_columns:
    counts = df[column].fillna("").astype(str).apply(
        lambda value: len(value.split(";")) if value.strip() else 0
    )

    print(f"\n{column}")
    print("Minimum:", counts.min())
    print("Maximum:", counts.max())
    print("Average:", round(counts.mean(), 2))


# 4. Check whether review fields have matching counts
print("\n4. REVIEW COUNT MISMATCHES")

review_counts = pd.DataFrame()

for column in review_columns:
    review_counts[column] = df[column].fillna("").astype(str).apply(
        lambda value: len(value.split(";")) if value.strip() else 0
    )

mismatch_mask = review_counts.nunique(axis=1) > 1

print("Products with mismatched review counts:", mismatch_mask.sum())

if mismatch_mask.any():
    print("\nFirst 10 mismatched products:")

    print(
        df.loc[mismatch_mask, ["product_id"] + review_columns]
        .head(10)
        .to_string(index=False)
    )


# 5. Check numeric ranges
print("\n5. NUMERIC DATA SUMMARY")

numeric_columns = [
    "discounted_price",
    "actual_price",
    "rating",
    "rating_count",
    "discount"
]

print(df[numeric_columns].describe())


# 6. Check empty strings
print("\n6. EMPTY STRING COUNTS")

for column in df.columns:
    empty_count = (
        df[column]
        .astype("string")
        .str.strip()
        .eq("")
        .sum()
    )

    if empty_count > 0:
        print(f"{column}: {empty_count}")


print("\n========== AUDIT COMPLETE ==========")
