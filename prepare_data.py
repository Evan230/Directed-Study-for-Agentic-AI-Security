
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SOURCE = BASE_DIR / "data" / "collisions_full.csv"
OUTPUT = BASE_DIR / "data" / "collisions.csv"

print("Looking for dataset at:", SOURCE)
print("Dataset exists:", SOURCE.exists())

COLUMNS = [
    "COLLISION_ID",
    "CRASH DATE",
    "CRASH TIME",
    "BOROUGH",
    "LATITUDE",
    "LONGITUDE",
    "ON STREET NAME",
    "CROSS STREET NAME",
    "NUMBER OF PERSONS INJURED",
    "NUMBER OF PERSONS KILLED",
    "CONTRIBUTING FACTOR VEHICLE 1",
    "CONTRIBUTING FACTOR VEHICLE 2",
]

START_DATE = "2026-01-01"
END_DATE = "2026-12-01"

filtered_chunks = []
total_records = 0
manhattan_records = 0
date_range_records = 0
coordinate_records = 0

# Process the large CSV in manageable chunks.
for chunk in pd.read_csv(
    SOURCE,
    usecols=COLUMNS,
    chunksize=100_000,
    dtype=str,
):
    total_records += len(chunk)

    chunk["CRASH DATE"] = pd.to_datetime(
    chunk["CRASH DATE"],
    format="%m/%d/%Y",
    errors="coerce",
)

    # Filter by borough.
    subset = chunk[
        chunk["BOROUGH"].str.strip().str.upper() == "MANHATTAN"
    ].copy()

    manhattan_records += len(subset)

    # Filter by date range.
    subset = subset[
        (subset["CRASH DATE"] >= START_DATE)
        & (subset["CRASH DATE"] < END_DATE)
    ].copy()

    date_range_records += len(subset)
    # Normalize street names.
    for column in ["ON STREET NAME", "CROSS STREET NAME"]:
        subset[column] = (
            subset[column].str.strip().str.upper()
        )

    # Keep plausible NYC coordinates; exclude missing and zero values.
    for column in ["LATITUDE", "LONGITUDE"]:
        subset[column] = pd.to_numeric(subset[column], errors="coerce")
    subset = subset[
        subset["LATITUDE"].between(40.4, 41.0)
        & subset["LONGITUDE"].between(-74.3, -73.6)
    ].copy()

    coordinate_records += len(subset)
    filtered_chunks.append(subset)

# Combine filtered records.
df = pd.concat(filtered_chunks, ignore_index=True)

df = df.drop_duplicates(subset=["COLLISION_ID"])

print("\n--- FILTER DIAGNOSTICS ---")
print("Total source records:", total_records)
print("Manhattan records:", manhattan_records)
print("Records within date range:", date_range_records)
print("Records with valid coordinates:", coordinate_records)

if df.empty:
    raise ValueError("No records matched the selected filters.")

# Group collisions into fixed coordinate cells.
df["HOTSPOT"] = (
    df["LATITUDE"].map(lambda x: f"{x:.4f}") + ", "
    + df["LONGITUDE"].map(lambda x: f"{x:.4f}")
)

# Convert injury and fatality counts to numeric values.
for column in [
    "NUMBER OF PERSONS INJURED",
    "NUMBER OF PERSONS KILLED",
]:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

df = df.sort_values(["CRASH DATE", "COLLISION_ID"])

# Save the prepared dataset.
df.to_csv(OUTPUT, index=False)

# Display summary statistics.
print("\n--- DATA PREPARATION RESULTS ---")
print("Original records:", total_records)
print("Filtered records:", len(df))
print("Unique hotspots:", df["HOTSPOT"].nunique())
print("Total injuries:", df["NUMBER OF PERSONS INJURED"].sum())
print("Total fatalities:", df["NUMBER OF PERSONS KILLED"].sum())

print("\nTop 10 hotspots by collision count:")
print(df["HOTSPOT"].value_counts().head(10))

print("\nTop 10 reported contributing factors (vehicle 1):")
print(df["CONTRIBUTING FACTOR VEHICLE 1"].value_counts().head(10))

print("\nDataset saved to:", OUTPUT)

