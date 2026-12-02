
import pandas as pd
from pathlib import Path

print("=" * 60)
print("DATASET 4 - ONS POPULATION PROJECTIONS")
print("=" * 60)

# Project folders
base_folder = Path(__file__).resolve().parent.parent
input_file = base_folder / "datasets" / "dataset4_population_projections.csv"
output_folder = base_folder / "datasets"

# Read the source dataset
df = pd.read_csv(input_file, low_memory=False)

# Identify available year columns
year_columns = [
    col for col in df.columns
    if str(col).isdigit() and 2022 <= int(col) <= 2047
]

if not year_columns:
    raise ValueError("No population year columns found.")

# Filter Buckinghamshire population records
bucks = df[
    (df["AREA_NAME"].astype(str).str.strip() == "Buckinghamshire") &
    (df["COMPONENT"].astype(str).str.strip() == "Population") &
    (df["SEX"].astype(str).str.strip().str.lower() == "persons")
].copy()

print("\nBUCKINGHAMSHIRE FILTER")
print("Records found:", len(bucks))
print("Area code:", bucks["AREA_CODE"].unique())
print("Area name:", bucks["AREA_NAME"].unique())
print("Age groups:", bucks["AGE_GROUP"].nunique())

if bucks.empty:
    raise ValueError("No Buckinghamshire records found.")

# Check data quality
print("\nDATA QUALITY CHECKS")
print("Missing values:", bucks.isnull().sum().sum())
print("Duplicate rows:", bucks.duplicated().sum())

# Export all age-group records
age_file = output_folder / "buckinghamshire_population_by_age.csv"
bucks.to_csv(age_file, index=False)

# Select the official All ages record
all_ages = bucks[
    bucks["AGE_GROUP"].astype(str).str.strip() == "All ages"
].copy()

if len(all_ages) != 1:
    raise ValueError(
        f"Expected exactly one All ages record, found {len(all_ages)}."
    )

# Calculate total population using All ages only
population_summary = pd.DataFrame({
    "year": [int(year) for year in year_columns],
    "total_population": [
        pd.to_numeric(all_ages.iloc[0][year], errors="raise")
        for year in year_columns
    ]
})

summary_file = output_folder / "buckinghamshire_population_summary.csv"
population_summary.to_csv(summary_file, index=False)

# Display corrected summary
print("\nCORRECTED POPULATION PROJECTION SUMMARY")
print(population_summary.to_string(index=False))

# Calculate population change
start_population = population_summary.iloc[0]["total_population"]
end_population = population_summary.iloc[-1]["total_population"]

change = end_population - start_population
percentage_change = (change / start_population) * 100

print("\nPOPULATION CHANGE")
print("Start year:", population_summary.iloc[0]["year"])
print("End year:", population_summary.iloc[-1]["year"])
print("Starting population:", round(start_population))
print("Ending population:", round(end_population))
print("Population change:", round(change))
print("Percentage change:", round(percentage_change, 2), "%")

print("\nEXPORTED FILES")
print(age_file)
print(summary_file)

print("\nDATASET 4 CLEANING COMPLETED!")
