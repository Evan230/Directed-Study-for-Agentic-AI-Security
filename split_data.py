from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

data = pd.read_csv(
    DATA_DIR / "collisions.csv",
    parse_dates=["CRASH DATE"]
)

CUTOFF = pd.Timestamp("2026-07-01")

historical = data[data["CRASH DATE"] < CUTOFF].copy()
evaluation = data[data["CRASH DATE"] >= CUTOFF].copy()

historical.to_csv(
    DATA_DIR / "collisions_historical.csv",
    index=False
)

evaluation.to_csv(
    DATA_DIR / "collisions_evaluation.csv",
    index=False
)

print("--- HISTORICAL DATA ---")
print("Records:", len(historical))
print("Unique hotspots:", historical["HOTSPOT"].nunique())
print(historical["HOTSPOT"].value_counts().head(10))

print("\n--- EVALUATION DATA ---")
print("Records:", len(evaluation))
print("Unique hotspots:", evaluation["HOTSPOT"].nunique())
print(evaluation["HOTSPOT"].value_counts().head(10))

print("\n--- ROAD CONDITION FACTORS ---")

for column in [
    "CONTRIBUTING FACTOR VEHICLE 1",
    "CONTRIBUTING FACTOR VEHICLE 2"
]:
    print("\n", column)
    print(historical[column].value_counts().to_string())

assert len(historical) + len(evaluation) == len(data)
assert historical["CRASH DATE"].max() < evaluation["CRASH DATE"].min()

print("\nData split completed successfully.")