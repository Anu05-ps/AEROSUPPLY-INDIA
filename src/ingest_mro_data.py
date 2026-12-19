
import pandas as pd
from pathlib import Path
from sqlalchemy import text
from db_connection import engine

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_ROOT = PROJECT_ROOT / "AEROSUPPLY-INDIA"

INPUT_FILE = (
    DATA_ROOT / "data" / "processed"
    / "dgca_car145_organisations_cleaned.csv"
)

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)

print("Records loaded:", len(df))


# ==========================================
# 2. SOURCE DETAILS
# ==========================================

SOURCE_NAME = "Directorate General of Civil Aviation"

DOCUMENT_TITLE = (
    "Lok Sabha Unstarred Question No. 634 - "
    "Maintenance, Repair and Overhaul Facilities"
)

SOURCE_URL = (
    "https://sansad.in/getFile/lsapps/loksabhaquestions/"
    "annex/184/AU634_e735hh.pdf?source=lsapps"
)

PUBLICATION_DATE = "2025-02-06"


# ==========================================
# 3. HELPER FUNCTION
# ==========================================

def clean_value(value):
    if pd.isna(value):
        return None

    return str(value).strip()


# ==========================================
# 4. DATABASE INGESTION
# ==========================================

new_organizations = 0
existing_organizations = 0
new_approvals = 0
existing_approvals = 0

with engine.begin() as connection:

    # --------------------------------------
    # Register source document
    # --------------------------------------

    source_result = connection.execute(
        text("""
            SELECT source_id
            FROM data_sources
            WHERE source_name = :source_name
              AND document_title = :document_title
              AND publication_date = :publication_date
            LIMIT 1
        """),
        {
            "source_name": SOURCE_NAME,
            "document_title": DOCUMENT_TITLE,
            "publication_date": PUBLICATION_DATE
        }
    ).fetchone()

    if source_result:
        source_id = source_result[0]

    else:
        source_id = connection.execute(
            text("""
                INSERT INTO data_sources (
                    source_name,
                    source_url,
                    document_title,
                    publication_date,
                    access_date,
                    source_type,
                    notes
                )
                VALUES (
                    :source_name,
                    :source_url,
                    :document_title,
                    :publication_date,
                    CURRENT_DATE,
                    :source_type,
                    :notes
                )
                RETURNING source_id
            """),
            {
                "source_name": SOURCE_NAME,
                "source_url": SOURCE_URL,
                "document_title": DOCUMENT_TITLE,
                "publication_date": PUBLICATION_DATE,
                "source_type": "Government parliamentary document",
                "notes": (
                    "Contains DGCA-approved CAR-145 organisation "
                    "list as of 2024-08-10. Extracted records "
                    "require manual verification against the PDF."
                )
            }
        ).scalar_one()

    print("Source registered. Source ID:", source_id)


    # --------------------------------------
    # Process organisations and approvals
    # --------------------------------------

    for _, row in df.iterrows():

        serial = str(int(row["source_serial_number"]))

        organization_name = clean_value(
            row["organization_name"]
        )

        raw_name = clean_value(
            row["organization_name_raw"]
        )

        address = clean_value(row["address"])

        region = clean_value(row["dgca_region"])

        pincode = clean_value(row["pincode"])

        pdf_page = int(row["source_page_in_pdf"])

        # ----------------------------------
        # Check existing organisation
        # ----------------------------------

        org_result = connection.execute(
            text("""
                SELECT organization_id
                FROM mro_organizations
                WHERE organization_name_raw = :raw_name
                  AND address IS NOT DISTINCT FROM :address
                LIMIT 1
            """),
            {
                "raw_name": raw_name,
                "address": address
            }
        ).fetchone()

        if org_result:
            organization_id = org_result[0]
            existing_organizations += 1

        else:
            organization_id = connection.execute(
                text("""
                    INSERT INTO mro_organizations (
                        organization_name,
                        organization_name_raw,
                        address,
                        postal_code,
                        country,
                        dgca_region,
                        organization_type
                    )
                    VALUES (
                        :organization_name,
                        :raw_name,
                        :address,
                        :postal_code,
                        'India',
                        :region,
                        'Unclassified'
                    )
                    RETURNING organization_id
                """),
                {
                    "organization_name": organization_name,
                    "raw_name": raw_name,
                    "address": address,
                    "postal_code": pincode,
                    "region": region
                }
            ).scalar_one()

            new_organizations += 1


        # ----------------------------------
        # Check existing approval record
        # ----------------------------------

        approval_result = connection.execute(
            text("""
                SELECT approval_id
                FROM approval_records
                WHERE source_id = :source_id
                  AND source_serial_number = :serial
                LIMIT 1
            """),
            {
                "source_id": source_id,
                "serial": serial
            }
        ).fetchone()

        if approval_result:
            existing_approvals += 1

        else:
            connection.execute(
                text("""
                    INSERT INTO approval_records (
                        organization_id,
                        source_id,
                        approval_reference,
                        approval_type,
                        approval_status,
                        source_page,
                        source_serial_number,
                        verification_status
                    )
                    VALUES (
                        :organization_id,
                        :source_id,
                        :approval_reference,
                        'CAR-145',
                        'Listed in source document',
                        :source_page,
                        :serial,
                        'Pending manual verification'
                    )
                """),
                {
                    "organization_id": organization_id,
                    "source_id": source_id,
                    "approval_reference": f"CAR-145 list entry {serial}",
                    "source_page": pdf_page,
                    "serial": serial
                }
            )

            new_approvals += 1


# ==========================================
# 5. INGESTION REPORT
# ==========================================

print("\n========== INGESTION REPORT ==========")

print("Input records:", len(df))
print("New organisations:", new_organizations)
print("Existing organisations:", existing_organizations)
print("New approval records:", new_approvals)
print("Existing approval records:", existing_approvals)

print("\nDatabase ingestion completed!")
