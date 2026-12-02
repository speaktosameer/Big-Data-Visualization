
import pandas as pd
from pathlib import Path

print("=" * 60)
print("DATASET 4 - ONS POPULATION PROJECTIONS")
print("=" * 60)

base_folder = Path(__file__).resolve().parent.parent
file_path = base_folder / "datasets" / "dataset4_population_projections.csv"

df = pd.read_csv(file_path, low_memory=False)

print("\nDATASET OVERVIEW")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nCOLUMN NAMES")
for column in df.columns:
    print("-", column)

print("\nFIRST 5 ROWS")
print(df.head().to_string())

print("\nMISSING VALUES")
print(df.isnull().sum().to_string())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nDATA TYPES")
print(df.dtypes.to_string())

print("\nINSPECTION COMPLETED")
