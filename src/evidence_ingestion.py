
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
