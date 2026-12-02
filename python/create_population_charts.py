
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Save charts in the visualisations folder
project_folder = Path(__file__).resolve().parent.parent
output_folder = project_folder / "visualisations"
output_folder.mkdir(exist_ok=True)

# Population trend data from your ONS export
years = list(range(2022, 2048))

population = [
    560688, 566087.081, 571213.225, 574958.822,
    578199.464, 581217.416, 584314.470, 587469.895,
    590546.360, 593571.016, 596733.230, 599916.015,
    602971.948, 605949.210, 608912.092, 611861.683,
    614823.591, 617806.271, 620767.032, 623697.536,
    626770.370, 629830.468, 632814.309, 635733.046,
    638611.503, 641449.176
]

# Chart 1: Population trend
fig, ax = plt.subplots(figsize=(14, 8))

ax.plot(years, population, marker="o", linewidth=2.5)

ax.set_title(
    "Buckinghamshire Population Projection, 2022–2047",
    fontsize=18
)
ax.set_xlabel("Year")
ax.set_ylabel("Projected population")
ax.set_xticks(years[::2])
ax.grid(axis="y", alpha=0.3)

for i, (year, value) in enumerate(zip(years, population)):
    offset = 10 if i % 2 == 0 else -16
    ax.annotate(
        f"{value:,.0f}",
        (year, value),
        xytext=(0, offset),
        textcoords="offset points",
        ha="center",
        fontsize=7,
        rotation=35
    )

fig.text(
    0.01, 0.01,
    "Source: ONS, 2022-based Subnational Population Projections. "
    "Buckinghamshire, persons, all ages.",
    fontsize=8
)

fig.tight_layout(rect=[0, 0.04, 1, 1])

fig.savefig(
    output_folder / "Buckinghamshire_Population_Trend_Annotated.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)


# Age group data
age_groups = ["0–15", "16–24", "25–34", "35–49", "50–64", "65+"]

population_2022 = [
    111861, 50085, 64511, 114149, 113825, 106257
]

population_2046 = [
    106863.781, 47570.937, 68445.221,
    137251.985, 128793.998, 149685.580
]

# Chart 2: Age group comparison
x = np.arange(len(age_groups))
width = 0.36

fig, ax = plt.subplots(figsize=(13, 8))

bars1 = ax.bar(
    x - width / 2,
    population_2022,
    width,
    label="2022"
)

bars2 = ax.bar(
    x + width / 2,
    population_2046,
    width,
    label="2046"
)

ax.set_title(
    "Buckinghamshire Population by Age Group: 2022 vs 2046",
    fontsize=18
)

ax.set_xlabel("Age group")
ax.set_ylabel("Projected population")
ax.set_xticks(x)
ax.set_xticklabels(age_groups)
ax.legend()
ax.grid(axis="y", alpha=0.3)

ax.bar_label(
    bars1,
    labels=[f"{v:,.0f}" for v in population_2022],
    padding=3,
    fontsize=9
)

ax.bar_label(
    bars2,
    labels=[f"{v:,.0f}" for v in population_2046],
    padding=3,
    fontsize=9
)

fig.text(
    0.01, 0.01,
    "Source: ONS, 2022-based Subnational Population Projections. "
    "Buckinghamshire, persons.",
    fontsize=8
)

fig.tight_layout(rect=[0, 0.04, 1, 1])

fig.savefig(
    output_folder / "Buckinghamshire_Population_Age_Bands_Annotated.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Both population charts created successfully!")
print("Saved in:", output_folder)
