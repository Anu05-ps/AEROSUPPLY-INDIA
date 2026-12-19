
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "vtaircrafts_source" / "data" / "latest" / "aircraft.csv"

# Uses your existing database connection configuration
from db_connection import engine

df = pd.read_csv(SOURCE)

# Map source columns to PostgreSQL columns
df = df.rename(columns={
    "reg": "registration_number",
    "hex": "hex_code",
    "operator": "operator_name",
    "operator_legal": "operator_legal_name",
    "permit_no": "permit_number",
    "model": "aircraft_model",
    "type_icao": "icao_type",
    "type_manufacturer": "manufacturer",
    "type_name": "aircraft_type",
    "wing": "wing_type",
    "role": "aircraft_role",
    "source_as_on": "reporting_date"
})

columns = [
    "registration_number", "hex_code",
    "operator_name", "operator_legal_name",
    "category", "permit_number", "permit_valid_until",
    "aircraft_model", "icao_type", "manufacturer",
    "aircraft_type", "wing_type", "seats", "seats_raw",
    "aircraft_role", "source_file", "reporting_date",
    "first_seen", "registered_on", "msn",
    "year_of_manufacture", "owner", "lessor"
]

df = df[columns].copy()

date_columns = [
    "permit_valid_until", "reporting_date",
    "first_seen", "registered_on"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

df["seats"] = pd.to_numeric(df["seats"], errors="coerce").astype("Int64")
df["year_of_manufacture"] = pd.to_numeric(
    df["year_of_manufacture"], errors="coerce"
).astype("Int64")

df = df.astype(object).where(pd.notna(df), None)

if df["registration_number"].duplicated().any():
    raise ValueError("Duplicate aircraft registrations detected.")

with engine.begin() as connection:
    connection.execute(text("DELETE FROM fleet_aircraft"))

    df.to_sql(
        "fleet_aircraft",
        connection,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=250
    )

print("Fleet ingestion completed.")
print("Records imported:", len(df))
print("Unique registrations:", df["registration_number"].nunique())
print("Reporting date:", df["reporting_date"].iloc[0])
