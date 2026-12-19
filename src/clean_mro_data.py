
import pandas as pd
import re
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent / "AEROSUPPLY-INDIA"

INPUT_FILE = (
    PROJECT_ROOT / "data" / "raw"
    / "dgca_car145_organisations_extracted_raw.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "processed"
    / "dgca_car145_organisations_cleaned.csv"
)

# ==========================================
# 2. LOAD RAW DATASET
# ==========================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)

print("Original records:", len(df))


# ==========================================
# 3. TEXT CLEANING
# ==========================================

def clean_text(value):
    if pd.isna(value):
        return None

    value = str(value)
    value = re.sub(r"\s+", " ", value)

    return value.strip(" ,.-")


# ==========================================
# 4. PINCODE EXTRACTION
# ==========================================

def extract_pincode(address):
    if pd.isna(address):
        return None

    matches = re.findall(
        r"(?<!\d)\d{6}(?!\d)",
        str(address)
    )

    return matches[-1] if matches else None


# ==========================================
# 5. CREATE CLEANED COLUMNS
# ==========================================

df["organization_name"] = (
    df["organization_name_raw"].apply(clean_text)
)

df["address"] = (
    df["address_raw"].apply(clean_text)
)

df["pincode"] = (
    df["address"].apply(extract_pincode)
)


# ==========================================
# 6. DATA QUALITY CLASSIFICATION
# ==========================================

def classify_record(row):

    issues = []

    if (
        pd.isna(row["organization_name"])
        or not str(row["organization_name"]).strip()
    ):
        issues.append("Name missing")

    if (
        pd.isna(row["address"])
        or not str(row["address"]).strip()
    ):
        issues.append("Address missing")

    elif pd.isna(row["pincode"]):
        issues.append("PIN code missing")

    if issues:
        return " | ".join(issues)

    return "Basic checks passed"


df["data_quality_flag"] = df.apply(
    classify_record,
    axis=1
)


# ==========================================
# 7. DUPLICATE SERIAL NUMBER CHECK
# ==========================================

df["duplicate_serial"] = df[
    "source_serial_number"
].duplicated(keep=False)


# ==========================================
# 8. VERIFICATION STATUS
# ==========================================

df["verification_status"] = (
    "Extracted - manual source verification pending"
)


# ==========================================
# 9. SAVE CLEANED DATASET
# ==========================================

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 10. DISPLAY DATA QUALITY REPORT
# ==========================================

print("\n========== CLEANING REPORT ==========")

print("Total records:", len(df))

print(
    "Records with PIN codes:",
    df["pincode"].notna().sum()
)

print(
    "\nData Quality Summary:"
)

print(
    df["data_quality_flag"].value_counts(
        dropna=False
    )
)

print(
    "\nDuplicate serial records:",
    df["duplicate_serial"].sum()
)

print(
    "\nRecords requiring manual review:",
    (df["data_quality_flag"] != "Basic checks passed").sum()
)

print("\nOutput saved to:")
print(OUTPUT_FILE)

print("\nCleaning process completed!")
