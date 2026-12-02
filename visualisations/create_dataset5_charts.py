
import json
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project folders
project_folder = Path(__file__).resolve().parent.parent
mongodb_folder = project_folder / "mongodb"
output_folder = project_folder / "visualisations"

output_folder.mkdir(exist_ok=True)


# Function to load JSON files
def load_json(filename):
    file_path = mongodb_folder / filename

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


# Chart 1: Volunteer role categories
categories = load_json("Volunteer_Role_Categories_Ranking.json")
df = pd.DataFrame(categories)

df = df.rename(columns={"_id": "Category"})
df = df.sort_values("listing_count", ascending=True).tail(10)

plt.figure(figsize=(11, 7))
plt.barh(df["Category"], df["listing_count"])
plt.title("Top 10 Volunteer Role Categories in Buckinghamshire")
plt.xlabel("Number of Advertised Listings")
plt.ylabel("Volunteer Category")
plt.tight_layout()
plt.savefig(output_folder / "chart1_role_categories.png", dpi=300)
plt.close()


# Chart 2: Opportunities by location
locations = load_json("Volunteer_Opportunities_by_Location.json")
df = pd.DataFrame(locations)

df = df.sort_values("total_opportunities", ascending=True)

plt.figure(figsize=(11, 7))
plt.barh(df["location"], df["total_opportunities"])
plt.title("Volunteer Opportunities by Location")
plt.xlabel("Number of Advertised Opportunities")
plt.ylabel("Location")
plt.tight_layout()
plt.savefig(output_folder / "chart2_opportunities_by_location.png", dpi=300)
plt.close()


# Chart 3: Advertised spots by organisation
spots = load_json("Volunteer_Spots_by_Organisation.json")
df = pd.DataFrame(spots)

df = df.sort_values("total_advertised_spots", ascending=True)

plt.figure(figsize=(11, 7))
plt.barh(df["organisation"], df["total_advertised_spots"])
plt.title("Advertised Volunteer Spots by Organisation")
plt.xlabel("Number of Advertised Spots")
plt.ylabel("Organisation")
plt.tight_layout()
plt.savefig(output_folder / "chart3_spots_by_organisation.png", dpi=300)
plt.close()


# Chart 4: Volunteer preferences
preferences = load_json("Volunteer_Preferences_Ranking.json")
df = pd.DataFrame(preferences)

df = df.sort_values("percentage", ascending=True)

plt.figure(figsize=(11, 7))
plt.barh(df["response"], df["percentage"])
plt.title("Volunteer Preferences in Buckinghamshire (N=49)")
plt.xlabel("Respondents Selecting Preference (%)")
plt.ylabel("Preference")
plt.tight_layout()
plt.savefig(output_folder / "chart4_volunteer_preferences.png", dpi=300)
plt.close()


# Chart 5: Barriers to volunteering
barriers = load_json("Volunteering_Barriers_Ranking.json")
df = pd.DataFrame(barriers)

df = df.sort_values("percentage", ascending=True)

plt.figure(figsize=(10, 6))
plt.barh(df["response"], df["percentage"])
plt.title("Reported Barriers to Volunteering (2022–2023)")
plt.xlabel("Reported Percentage (%)")
plt.ylabel("Barrier")
plt.tight_layout()
plt.savefig(output_folder / "chart5_volunteering_barriers.png", dpi=300)
plt.close()


print("ALL FIVE CHARTS CREATED SUCCESSFULLY!")
print("Charts saved in:", output_folder)

for chart in sorted(output_folder.glob("chart*.png")):
    print(chart.name)
