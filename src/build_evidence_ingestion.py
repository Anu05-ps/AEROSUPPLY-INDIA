from pathlib import Path

root = Path(__file__).resolve().parent.parent
src = root / "src"
src.mkdir(exist_ok=True)

module = r'''
import pandas as pd
from sqlalchemy import text
from db_connection import engine

REQUIRED = [
    "organization_id", "approval_reference", "approval_rating",
    "aircraft_type", "engine_type", "component_name",
    "maintenance_scope", "base_or_line", "evidence_source",
    "evidence_date", "verification_status"
]

INSERT_SQL = text("""
INSERT INTO mro_capability_evidence (
    organization_id, approval_reference, approval_rating,
    aircraft_type, engine_type, component_name,
    maintenance_scope, base_or_line, evidence_source,
    evidence_date, verification_status
) VALUES (
    :organization_id, :approval_reference, :approval_rating,
    :aircraft_type, :engine_type, :component_name,
    :maintenance_scope, :base_or_line, :evidence_source,
    :evidence_date, :verification_status
)
""")

def clean(value):
    if pd.isna(value):
        return None
    value = str(value).strip()
    return value or None

def validate_and_ingest(df):
    df = df.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]

    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        return None, f"Missing required columns: {', '.join(missing)}"

    with engine.begin() as conn:
        org_rows = conn.execute(
            text("SELECT organization_id FROM mro_organizations")
        ).fetchall()
        valid_orgs = {int(r[0]) for r in org_rows}

        existing_rows = conn.execute(text("""
            SELECT organization_id, approval_reference, approval_rating,
                   aircraft_type, engine_type, component_name,
                   evidence_source
            FROM mro_capability_evidence
        """)).fetchall()

        existing = {
            tuple(clean(x) for x in row)
            for row in existing_rows
        }

        accepted = []
        rejected = []
        seen_batch = set()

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

            if not record["approval_reference"]:
                errors.append("Missing approval reference")

            if not record["evidence_source"]:
                errors.append("Missing evidence source")

            if not any(record[x] for x in [
                "aircraft_type", "engine_type", "component_name"
            ]):
                errors.append("Provide aircraft type, engine type or component")

            try:
                date_value = pd.to_datetime(
                    record["evidence_date"], errors="raise"
                ).date()
            except Exception:
                date_value = None
                errors.append("Missing or invalid evidence date")

            status = (record["verification_status"] or "Pending").strip().title()
            if status not in ("Pending", "Verified"):
                errors.append("Status must be Pending or Verified")

            if org_id is not None:
                record["organization_id"] = org_id

            record["evidence_date"] = date_value
            record["verification_status"] = status

            key = tuple(record[x] for x in [
                "organization_id", "approval_reference", "approval_rating",
                "aircraft_type", "engine_type", "component_name",
                "evidence_source"
            ])

            if key in existing or key in seen_batch:
                errors.append("Duplicate evidence record")

            if errors:
                rejected.append({
                    "csv_row": int(index) + 2,
                    "organisation_id": record["organization_id"],
                    "aircraft_type": record["aircraft_type"],
                    "errors": "; ".join(errors)
                })
            else:
                accepted.append(record)
                seen_batch.add(key)

        if accepted:
            conn.execute(INSERT_SQL, accepted)

    report = pd.DataFrame(rejected)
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
    return (summary, report), None
'''

(src / "evidence_ingestion.py").write_text(module, encoding="utf-8")

app_path = root / "app.py"
app = app_path.read_text(encoding="utf-8")

marker = '    st.subheader("Collect approval evidence")'

ui = '''
    st.subheader("Upload and validate approval evidence")
    from evidence_ingestion import validate_and_ingest

    uploaded = st.file_uploader(
        "Upload completed MRO capability evidence CSV",
        type=["csv"],
        key="mro_evidence_upload"
    )

    if uploaded is not None:
        try:
            preview = pd.read_csv(uploaded)
            st.write("Uploaded records:", len(preview))
            st.dataframe(preview.head(10), use_container_width=True)

            if st.button("Validate and import evidence", type="primary"):
                result, error = validate_and_ingest(preview)

                if error:
                    st.error(error)
                else:
                    summary, rejected = result
                    st.success(
                        f"Imported {summary['accepted']} records. "
                        f"Verified: {summary['verified_inserted']}; "
                        f"Pending: {summary['pending_inserted']}; "
                        f"Rejected: {summary['rejected']}."
                    )
                    if not rejected.empty:
                        st.warning("Some records need correction.")
                        st.dataframe(rejected, use_container_width=True)
                        st.download_button(
                            "Download rejected records report",
                            rejected.to_csv(index=False),
                            file_name="mro_evidence_rejections.csv",
                            mime="text/csv"
                        )
                    st.info("Refresh the page to update dependency analysis.")

        except Exception as exc:
            st.error(f"Could not read uploaded CSV: {exc}")

'''

if marker not in app:
    raise RuntimeError("Could not find evidence collection section in app.py")

if "Upload and validate approval evidence" not in app:
    app = app.replace(marker, ui + marker)

app_path.write_text(app, encoding="utf-8")

print("Evidence ingestion module created.")
print("CSV upload and validation interface added to Streamlit.")
