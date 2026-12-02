
import pandas as pd
from pathlib import Path

print("=" * 60)
print("DATASET 3 - CHARITY COMMISSION DATA")
print("=" * 60)

# Project folders
base_folder = Path(__file__).resolve().parent.parent
data_folder = base_folder / "datasets"
data_folder.mkdir(exist_ok=True)

# Input files
charity_file = data_folder / "publicextract.charity.json"
area_file = data_folder / "publicextract.charity_area_of_operation.json"
classification_file = data_folder / "publicextract.charity_classification.json"

# Also check the upload folder if files are not in datasets
upload_folder = Path("/mnt/data")

def locate_file(filename):
    project_path = data_folder / filename
    upload_path = upload_folder / filename

    if project_path.exists():
        return project_path
    if upload_path.exists():
        return upload_path

    raise FileNotFoundError(f"Cannot find {filename}")

charity_file = locate_file("publicextract.charity.json")
area_file = locate_file("publicextract.charity_area_of_operation.json")
classification_file = locate_file("publicextract.charity_classification.json")

# Read JSON files
print("\nReading the three source files...")


import json

def load_charity_json(file_path):
    print(f"Reading: {file_path.name}")

    # Read the file and remove UTF-8 BOM characters
    text = file_path.read_text(encoding="utf-8-sig")
    text = text.replace("\ufeff", "")

    # Parse the JSON data
    records = json.loads(text)

    # Convert JSON records into a DataFrame
    return pd.json_normalize(records)


charities = load_charity_json(charity_file)
areas = load_charity_json(area_file)
classifications = load_charity_json(classification_file)


print("Charity records:", len(charities))
print("Area records:", len(areas))
print("Classification records:", len(classifications))

# Check required linking columns
for name, frame in [
    ("Charities", charities),
    ("Areas", areas),
    ("Classifications", classifications)
]:
    if "organisation_number" not in frame.columns:
        raise ValueError(
            f"organisation_number is missing from {name}"
        )

# Find Buckinghamshire operating areas
bucks_areas = areas[
    areas["geographic_area_description"]
    .astype(str)
    .str.strip()
    .str.casefold()
    .eq("buckinghamshire")
].copy()

# Keep only local authority area records
bucks_areas = bucks_areas[
    bucks_areas["geographic_area_type"]
    .astype(str)
    .str.strip()
    .str.casefold()
    .eq("local authority")
].copy()

# Unique charity organisation numbers
bucks_ids = bucks_areas["organisation_number"].dropna().unique()

print("\nBuckinghamshire area records:", len(bucks_areas))
print("Unique charities operating in Buckinghamshire:", len(bucks_ids))

# Match charity records to Buckinghamshire organisation numbers
bucks_charities = charities[
    charities["organisation_number"].isin(bucks_ids)
].copy()

# Keep currently registered charities
active_charities = bucks_charities[
    bucks_charities["charity_registration_status"]
    .astype(str)
    .str.strip()
    .str.casefold()
    .eq("registered")
].copy()

active_ids = active_charities["organisation_number"].dropna().unique()

# Keep Buckinghamshire area records for active charities
active_areas = bucks_areas[
    bucks_areas["organisation_number"].isin(active_ids)
].copy()

# Keep classification records for active charities
active_classifications = classifications[
    classifications["organisation_number"].isin(active_ids)
].copy()

# Remove duplicate records, if any
active_charities = active_charities.drop_duplicates(
    subset=["organisation_number"]
)

active_areas = active_areas.drop_duplicates()

active_classifications = active_classifications.drop_duplicates()

# Data quality checks
print("\n" + "=" * 60)
print("DATA QUALITY CHECKS")
print("=" * 60)

print("Active Buckinghamshire charities:", len(active_charities))
print("Buckinghamshire area records:", len(active_areas))
print("Classification records:", len(active_classifications))

print("\nDuplicate charity IDs:",
      active_charities["organisation_number"].duplicated().sum())

print("\nMissing values in charity data:")
print(active_charities.isnull().sum().sort_values(ascending=False).head(10))

# Export cleaned datasets
active_charities.to_csv(
    data_folder / "dataset3_buckinghamshire_charities.csv",
    index=False
)

active_areas.to_csv(
    data_folder / "dataset3_buckinghamshire_areas.csv",
    index=False
)

active_classifications.to_csv(
    data_folder / "dataset3_buckinghamshire_classifications.csv",
    index=False
)

print("\n" + "=" * 60)
print("DATASET 3 CLEANING COMPLETED")
print("=" * 60)

print("Three cleaned CSV files have been saved in:")
print(data_folder)
