
import csv
from pathlib import Path
from pymongo import MongoClient

# Locate the CSV file in the datasets folder
project_folder = Path(__file__).resolve().parent.parent
csv_file = project_folder / "datasets" / "buckinghamshire_population_summary.csv"

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["VolunteerWorkforceDB"]
collection = db["population_summary_fixed"]

# Read the CSV
documents = []

with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        documents.append({
            "year": int(row["year"]),
            "total_population": float(row["total_population"])
        })

# Replace the incomplete documents in this collection
collection.delete_many({})

if documents:
    collection.insert_many(documents)

# Verify the import
print("Documents imported:", collection.count_documents({}))
print("First document:", collection.find_one({"year": 2022}))

client.close()
