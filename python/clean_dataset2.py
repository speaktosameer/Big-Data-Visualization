
import pandas as pd
from pathlib import Path

print("=" * 60)
print("DATASET 2 - COMMUNITY IMPACT BUCKS")
print("=" * 60)

# 1. Project folder locations
base_folder = Path(__file__).resolve().parent.parent
output_folder = base_folder / "datasets"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "dataset2_community_impact_bucks.csv"

# 2. Create structured records from the published report
records = [

    # VOLUNTEERING PULSE SURVEY - FEBRUARY 2024
    # Question: Do you have enough volunteers to fulfil
    # your objectives and plans for the future?
    # Source: PDF page 19, 49 responses

    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer availability",
        "indicator": "Enough volunteers for future objectives",
        "response": "1",
        "count": 2,
        "percentage": 4.1,
        "sample_size": 49,
        "source_page": 19
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer availability",
        "indicator": "Enough volunteers for future objectives",
        "response": "2",
        "count": 14,
        "percentage": 28.5,
        "sample_size": 49,
        "source_page": 19
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer availability",
        "indicator": "Enough volunteers for future objectives",
        "response": "3",
        "count": 18,
        "percentage": 36.7,
        "sample_size": 49,
        "source_page": 19
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer availability",
        "indicator": "Enough volunteers for future objectives",
        "response": "4",
        "count": 9,
        "percentage": 18.4,
        "sample_size": 49,
        "source_page": 19
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer availability",
        "indicator": "Enough volunteers for future objectives",
        "response": "5",
        "count": 6,
        "percentage": 12.2,
        "sample_size": 49,
        "source_page": 19
    },

    # VOLUNTEER ROLE PREFERENCES
    # Source: PDF page 30, 49 responses

    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Flexible timings",
        "count": 37,
        "percentage": 75.5,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Weekdays during the day",
        "count": 33,
        "percentage": 67.3,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Weekends",
        "count": 29,
        "percentage": 59.2,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Evenings",
        "count": 23,
        "percentage": 46.9,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Online volunteering from home",
        "count": 21,
        "percentage": 42.9,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "One-off opportunities",
        "count": 18,
        "percentage": 36.7,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Term-time only",
        "count": 13,
        "percentage": 26.5,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Taster sessions",
        "count": 10,
        "percentage": 20.4,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Short-term opportunities",
        "count": 10,
        "percentage": 20.4,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Group volunteering",
        "count": 10,
        "percentage": 20.4,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Opportunities for young people",
        "count": 14,
        "percentage": 28.6,
        "sample_size": 49,
        "source_page": 30
    },
    {
        "survey_name": "Community Impact Bucks Volunteering Pulse Survey",
        "survey_date": "February 2024",
        "geography": "Buckinghamshire",
        "category": "Volunteer preferences",
        "indicator": "Preferred volunteering arrangement",
        "response": "Opportunities for under 16s",
        "count": 4,
        "percentage": 8.2,
        "sample_size": 49,
        "source_page": 30
    },

    # BARRIERS TO VOLUNTEERING
    # Source: PDF pages 22-23
    # The report does not state the denominator for
    # these individual percentages, so sample_size is blank.

    {
        "survey_name": "Volunteering in Buckinghamshire Research",
        "survey_date": "November 2022 - February 2023",
        "geography": "Buckinghamshire",
        "category": "Volunteering barriers",
        "indicator": "Barrier to volunteering",
        "response": "Not enough spare time",
        "count": None,
        "percentage": 44.0,
        "sample_size": None,
        "source_page": 22
    },
    {
        "survey_name": "Volunteering in Buckinghamshire Research",
        "survey_date": "November 2022 - February 2023",
        "geography": "Buckinghamshire",
        "category": "Volunteering barriers",
        "indicator": "Barrier to volunteering",
        "response": "Do not know how to find volunteering opportunities",
        "count": None,
        "percentage": 42.0,
        "sample_size": None,
        "source_page": 22
    },
    {
        "survey_name": "Volunteering in Buckinghamshire Research",
        "survey_date": "November 2022 - February 2023",
        "geography": "Buckinghamshire",
        "category": "Volunteering barriers",
        "indicator": "Could not find a suitable role",
        "response": "Lack of relevant opportunities",
        "count": None,
        "percentage": 32.0,
        "sample_size": None,
        "source_page": 23
    }
]

# 3. Convert records into a DataFrame
df = pd.DataFrame(records)

# 4. Display dataset information
print("\n1. DATASET OVERVIEW")
print("-" * 40)
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("\nColumns:")
for column in df.columns:
    print("-", column)

# 5. Check missing values
print("\n2. MISSING VALUE ANALYSIS")
print("-" * 40)
print(df.isnull().sum())

# 6. Check duplicate records
print("\n3. DUPLICATE ANALYSIS")
print("-" * 40)
print("Duplicate records:", df.duplicated().sum())

# 7. Check categories
print("\n4. CATEGORY SUMMARY")
print("-" * 40)
print(df["category"].value_counts())

# 8. Show the records
print("\n5. DATA PREVIEW")
print("-" * 40)
print(df.to_string(index=False))

# 9. Export CSV
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("\n6. EXPORT")
print("-" * 40)
print("CSV successfully exported:")
print(output_file)

print("\nDATASET 2 PROCESSING COMPLETED!")
print("=" * 60)
