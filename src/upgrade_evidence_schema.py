from pathlib import Path
from sqlalchemy import text
import csv

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed"
SRC = ROOT / "src"

DATA.mkdir(parents=True, exist_ok=True)

# 1. Safely extend the evidence table.
with __import__("sys").path.__class__ if False else open(__file__, "r"):
    pass

import sys
sys.path.insert(0, str(SRC))
from db_connection import engine

migration = """
ALTER TABLE mro_capability_evidence
ADD COLUMN IF NOT EXISTS approval_authority VARCHAR(100),
ADD COLUMN IF NOT EXISTS approval_country VARCHAR(100),
ADD COLUMN IF NOT EXISTS approval_validity_date DATE,
ADD COLUMN IF NOT EXISTS evidence_url TEXT;
"""

with engine.begin() as conn:
    conn.execute(text(migration))

# 2. Update evidence template.
fields = [
    "organization_id", "approval_reference", "approval_authority",
    "approval_country", "approval_rating", "aircraft_type",
    "engine_type", "component_name", "maintenance_scope",
    "base_or_line", "evidence_source", "evidence_url",
    "evidence_date", "approval_validity_date", "verification_status"
]

template = DATA / "mro_capability_evidence_template.csv"
with template.open("w", newline="", encoding="utf-8-sig") as f:
    csv.DictWriter(f, fieldnames=fields).writeheader()

# 3. Replace ingestion module with authority-aware validation.
module = r'''
import pandas as pd
from sqlalchemy import text
from db_connection import engine

REQUIRED = [
    "organization_id", "approval_reference", "approval_authority",
    "approval_country", "approval_rating", "aircraft_type",
    "engine_type", "component_name", "maintenance_scope",
    "base_or_line", "evidence_source", "evidence_url",
    "evidence_date", "approval_validity_date", "verification_status"
]

INSERT_SQL = text("""
INSERT INTO mro_capability_evidence (
    organization_id, approval_reference, approval_authority,
    approval_country, approval_rating, aircraft_type, engine_type,
    component_name, maintenance_scope, base_or_line, evidence_source,
    evidence_url, evidence_date, approval_validity_date, verification_status
) VALUES (
    :organization_id, :approval_reference, :approval_authority,
    :approval_country, :approval_rating, :aircraft_type, :engine_type,
    :component_name, :maintenance_scope, :base_or_line, :evidence_source,
    :evidence_url, :evidence_date, :approval_validity_date, :verification_status
)
""")

def clean(value):
    if pd.isna(value):
        return None
    value = str(value).strip()
    return value or None

def parse_date(value, required=False):
    if not value:
        return None
    try:
        return pd.to_datetime(value, errors="raise").date()
    except Exception:
        raise ValueError("Invalid date")

def validate_and_ingest(df):
    df = df.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]

    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        return None, f"Missing columns: {', '.join(missing)}"

    accepted, rejected = [], []

    with engine.begin() as conn:
        valid_orgs = {
            int(r[0]) for r in conn.execute(
                text("SELECT organization_id FROM mro_organizations")
            ).fetchall()
        }

        existing = {
            tuple(str(v or "").strip().lower() for v in row)
            for row in conn.execute(text("""
                SELECT organization_id, approval_reference, approval_authority,
                       approval_country, aircraft_type, engine_type,
                       component_name, evidence_url
                FROM mro_capability_evidence
            """)).fetchall()
        }

        seen = set()

        for index, row in df.iterrows():
            record = {c: clean(row[c]) for c in REQUIRED}
            errors = []

            try:
                org_id = int(float(record["organization_id"]))
                if org_id not in valid_orgs:
                    errors.append("Unknown organisation ID")
            except (ValueError, TypeError):
                org_id = None
                errors.append("Invalid organisation ID")

            record["organization_id"] = org_id

            for field in [
                "approval_reference", "approval_authority",
                "approval_country", "evidence_source"
            ]:
                if not record[field]:
                    errors.append(f"Missing {field}")

            if not record["evidence_url"]:
                errors.append("Missing evidence URL")

            if not any(record[x] for x in [
                "aircraft_type", "engine_type", "component_name"
            ]):
                errors.append("Aircraft, engine or component scope required")

            try:
                record["evidence_date"] = parse_date(
                    record["evidence_date"], required=True
                )
                if record["evidence_date"] is None:
                    raise ValueError()
            except Exception:
                errors.append("Missing or invalid evidence date")
                record["evidence_date"] = None

            try:
                record["approval_validity_date"] = parse_date(
                    record["approval_validity_date"]
                )
            except Exception:
                errors.append("Invalid approval validity date")
                record["approval_validity_date"] = None

            status = (record["verification_status"] or "Pending").title()
            if status not in ["Pending", "Verified"]:
                errors.append("Status must be Pending or Verified")
            record["verification_status"] = status

            key_fields = [
                "organization_id", "approval_reference", "approval_authority",
                "approval_country", "aircraft_type", "engine_type",
                "component_name", "evidence_url"
            ]
            key = tuple(
                str(record[x] or "").strip().lower() for x in key_fields
            )

            if key in existing or key in seen:
                errors.append("Duplicate evidence record")

            if errors:
                rejected.append({
                    "csv_row": int(index) + 2,
                    "organization_id": org_id,
                    "errors": "; ".join(errors)
                })
            else:
                accepted.append(record)
                seen.add(key)

        if accepted:
            conn.execute(INSERT_SQL, accepted)

    summary = {
        "accepted": len(accepted),
        "rejected": len(rejected),
        "verified_inserted": sum(
            r["verification_status"] == "Verified" for r in accepted
        ),
        "pending_inserted": sum(
            r["verification_status"] == "Pending" for r in accepted
        )
    }
    return (summary, pd.DataFrame(rejected)), None
'''

(SRC / "evidence_ingestion.py").write_text(module, encoding="utf-8")

# 4. Restrict dependency analysis to verified Indian DGCA evidence.
app_path = ROOT / "app.py"
app = app_path.read_text(encoding="utf-8")

start = app.find('    evidence = load_data("""', app.find("# Fleet-MRO Evidence Analysis"))
end = app.find('    """)', start)

if start == -1 or end == -1:
    raise RuntimeError("Could not locate dependency evidence query in app.py")

new_query = '''    evidence = load_data("""
        SELECT e.organization_id, o.organization_name,
               e.aircraft_type, e.engine_type, e.component_name,
               e.maintenance_scope, e.approval_reference,
               e.evidence_source, e.evidence_url,
               e.approval_authority, e.approval_country,
               e.approval_validity_date, e.verification_status
        FROM mro_capability_evidence e
        LEFT JOIN mro_organizations o
          ON o.organization_id = e.organization_id
        WHERE LOWER(TRIM(COALESCE(e.verification_status, ''))) = 'verified'
          AND LOWER(TRIM(COALESCE(e.approval_authority, ''))) = 'dgca'
          AND LOWER(TRIM(COALESCE(e.approval_country, ''))) = 'india'
    ''' + ')'

app = app[:start] + new_query + app[end + len('    """)'):]

app_path.write_text(app, encoding="utf-8")

print("Database schema upgraded.")
print("Authority-aware evidence ingestion module installed.")
print("CSV template updated.")
print("Dependency analysis now counts only verified Indian DGCA evidence.")
