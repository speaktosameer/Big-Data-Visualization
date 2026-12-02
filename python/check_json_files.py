
from pathlib import Path

folder = Path(__file__).resolve().parent.parent / "datasets"

files = [
    "publicextract.charity.json",
    "publicextract.charity_area_of_operation.json",
    "publicextract.charity_classification.json"
]

for filename in files:
    path = folder / filename

    print("\nFILE:", filename)

    if not path.exists():
        print("NOT FOUND")
        continue

    print("Size:", path.stat().st_size, "bytes")

    with open(path, "rb") as f:
        print("First 100 bytes:", repr(f.read(100)))
