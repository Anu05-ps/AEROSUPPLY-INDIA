
import pandas as pd
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent / "AEROSUPPLY-INDIA"

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "mro_organizations_export.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "mro_locations_review.csv"

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)

STATES = [
    "ANDHRA PRADESH", "ARUNACHAL PRADESH", "ASSAM", "BIHAR",
    "CHHATTISGARH", "GOA", "GUJARAT", "HARYANA",
    "HIMACHAL PRADESH", "JHARKHAND", "KARNATAKA", "KERALA",
    "MADHYA PRADESH", "MAHARASHTRA", "MANIPUR", "MEGHALAYA",
    "MIZORAM", "NAGALAND", "ODISHA", "PUNJAB", "RAJASTHAN",
    "SIKKIM", "TAMIL NADU", "TELANGANA", "TRIPURA",
    "UTTAR PRADESH", "UTTARAKHAND", "WEST BENGAL"
]

UNION_TERRITORIES = [
    "DELHI", "PUDUCHERRY", "CHANDIGARH",
    "LADAKH", "JAMMU AND KASHMIR",
    "ANDAMAN AND NICOBAR ISLANDS",
    "DADRA AND NAGAR HAVELI AND DAMAN AND DIU",
    "LAKSHADWEEP"
]

def find_location_type(address):
    if pd.isna(address):
        return None, None, "Unresolved"

    text = str(address).upper()

    state_matches = [
        name for name in STATES
        if re.search(
            rf"(?<![A-Z]){re.escape(name)}(?![A-Z])",
            text
        )
    ]

    ut_matches = [
        name for name in UNION_TERRITORIES
        if re.search(
            rf"(?<![A-Z]){re.escape(name)}(?![A-Z])",
            text
        )
    ]

    if len(state_matches) == 1 and not ut_matches:
        return state_matches[0], None, "State - Review"

    if len(ut_matches) == 1 and not state_matches:
        return None, ut_matches[0], "Union Territory - Review"

    return None, None, "Unresolved - Manual Review"


results = df["address"].apply(find_location_type)

df["state_candidate"] = results.apply(lambda x: x[0])
df["union_territory_candidate"] = results.apply(lambda x: x[1])
df["administrative_area_type"] = results.apply(lambda x: x[2])

# City extraction will be developed separately.
df["city_candidate"] = None

df["location_evidence"] = df.apply(
    lambda row: (
        f"Explicit state name: {row['state_candidate']}"
        if pd.notna(row["state_candidate"])
        else (
            f"Explicit Union Territory name: {row['union_territory_candidate']}"
            if pd.notna(row["union_territory_candidate"])
            else "No unique state or UT name detected"
        )
    ),
    axis=1
)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

print("\n========== LOCATION REVIEW REPORT ==========")
print("Total records:", len(df))
print("\nAdministrative area classification:")
print(df["administrative_area_type"].value_counts())

print("\nState distribution:")
print(df["state_candidate"].value_counts())

print("\nUnion Territory distribution:")
print(df["union_territory_candidate"].value_counts())

print("\nRecords requiring manual review:",
      (df["administrative_area_type"] == "Unresolved - Manual Review").sum())

print("\nOutput saved to:", OUTPUT_FILE)
