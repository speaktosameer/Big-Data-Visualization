
import pandas as pd
from pathlib import Path

# ==========================================
# DATASET 1: VOLUNTEERING STATISTICS
# Project: Buckinghamshire Volunteer Workforce
# Source: DCMS Community and Engagement Survey
# ==========================================

print("=" * 55)
print("DATASET 1 - VOLUNTEERING STATISTICS")
print("=" * 55)

# 1. Define file paths
base_folder = Path(__file__).resolve().parent.parent
input_file = base_folder / "datasets" / "dataset1_volunteering.ods"
output_folder = base_folder / "datasets"

# 2. Check whether the original file exists
if not input_file.exists():
    raise FileNotFoundError(
        f"Dataset not found: {input_file}"
    )

# 3. Read worksheet G3
df = pd.read_excel(
    input_file,
    sheet_name="G3",
    engine="odf",
    header=7
)

# 4. Remove completely empty rows
df = df.dropna(how="all").copy()

# 5. Display basic dataset information
print("\n1. DATASET OVERVIEW")
print("-" * 40)

print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumn names:")
for column in df.columns:
    print("-", column)

# 6. Missing value analysis
print("\n2. MISSING VALUE ANALYSIS")
print("-" * 40)

missing_values = df.isnull().sum()

print(missing_values)

print(
    "\nTotal missing cells:",
    int(missing_values.sum())
)

# 7. Duplicate analysis
print("\n3. DUPLICATE ANALYSIS")
print("-" * 40)

duplicates = df.duplicated().sum()

print("Duplicate records:", duplicates)

# 8. Identify records with missing geographical codes
print("\n4. MISSING GEOGRAPHICAL RECORDS")
print("-" * 40)

missing_geo = df[df["LAD25 code"].isna()]

print("Number of records:", len(missing_geo))

if not missing_geo.empty:
    print(missing_geo.to_string(index=False))

# 9. Extract exact Buckinghamshire local authority
print("\n5. BUCKINGHAMSHIRE RECORDS")
print("-" * 40)

bucks = df[
    (df["Question"] == "Local authority district") &
    (df["Response Breakdown"] == "Buckinghamshire")
].copy()

print(bucks.to_string(index=False))
print("\nBuckinghamshire records:", len(bucks))

# 10. Extract all local authority records
print("\n6. ALL LOCAL AUTHORITY RECORDS")
print("-" * 40)

local_authorities = df[
    df["Question"] == "Local authority district"
].copy()

print("Local authority records:", len(local_authorities))

# 11. Extract England-wide total
print("\n7. ENGLAND-WIDE TOTAL")
print("-" * 40)

national_total = df[
    df["Question"] ==
    "Formal volunteering at least once a month in the last 12 months"
].copy()

print(national_total.to_string(index=False))
print("England-wide total records:", len(national_total))

# 12. Export the cleaned datasets
print("\n8. EXPORTING CSV FILES")
print("-" * 40)

# Complete G3 dataset
df.to_csv(
    output_folder / "dataset1_cleaned.csv",
    index=False
)

# Buckinghamshire only
bucks.to_csv(
    output_folder / "buckinghamshire_volunteering.csv",
    index=False
)

# All local authorities
local_authorities.to_csv(
    output_folder / "all_local_authorities.csv",
    index=False
)

# England-wide comparison
national_total.to_csv(
    output_folder / "england_volunteering_total.csv",
    index=False
)

print("Successfully exported:")
print("- dataset1_cleaned.csv")
print("- buckinghamshire_volunteering.csv")
print("- all_local_authorities.csv")
print("- england_volunteering_total.csv")

# 13. Final summary
print("\n9. FINAL SUMMARY")
print("-" * 40)

print("Original dataset rows:", len(df))
print("Original dataset columns:", len(df.columns))
print("Duplicate records:", duplicates)
print("Buckinghamshire records:", len(bucks))
print("Local authority records:", len(local_authorities))
print("England-wide total records:", len(national_total))

print("\nDATASET 1 PROCESSING COMPLETED!")
print("=" * 55)
