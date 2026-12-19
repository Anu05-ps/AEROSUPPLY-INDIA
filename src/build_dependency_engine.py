from pathlib import Path
import csv

root = Path(__file__).resolve().parent.parent
app_path = root / "app.py"
data_dir = root / "AEROSUPPLY-INDIA" / "data" / "processed"
data_dir.mkdir(parents=True, exist_ok=True)

# Create an evidence collection template.
template = data_dir / "mro_capability_evidence_template.csv"
fields = [
    "organization_id",
    "approval_reference",
    "approval_rating",
    "aircraft_type",
    "engine_type",
    "component_name",
    "maintenance_scope",
    "base_or_line",
    "evidence_source",
    "evidence_date",
    "verification_status"
]

if not template.exists():
    with template.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

app = app_path.read_text(encoding="utf-8")

start = app.find("# Fleet-MRO Evidence Analysis")
end = app.find("# Data Quality")

if start == -1 or end == -1 or end <= start:
    raise RuntimeError("Could not locate the existing Fleet-MRO section. No app changes made.")

section = r'''
# Fleet-MRO Evidence Analysis
elif page == "Fleet-MRO Evidence Analysis":
    st.header("Fleet-to-MRO Capability Dependency Intelligence")
    st.write(
        "Assess the relationship between India's scheduled aircraft fleet "
        "and verified domestic maintenance capability evidence."
    )

    fleet = load_data("""
        SELECT manufacturer, aircraft_family,
               SUM(aircraft_count) AS fleet_count
        FROM v_fleet_aircraft_family
        WHERE LOWER(category) = 'scheduled'
        GROUP BY manufacturer, aircraft_family
        ORDER BY fleet_count DESC
    """)

    evidence = load_data("""
        SELECT e.organization_id, o.organization_name,
               e.aircraft_type, e.engine_type, e.component_name,
               e.maintenance_scope, e.approval_reference,
               e.evidence_source, e.verification_status
        FROM mro_capability_evidence e
        LEFT JOIN mro_organizations o
          ON o.organization_id = e.organization_id
        WHERE LOWER(TRIM(COALESCE(e.verification_status, ''))) = 'verified'

        UNION ALL

        SELECT ar.organization_id, o.organization_name,
               ac.aircraft_type, ac.engine_type, ac.component_name,
               ac.limitation AS maintenance_scope,
               ar.approval_reference,
               ac.evidence_text AS evidence_source,
               ac.verification_status
        FROM approval_capabilities ac
        JOIN approval_records ar ON ar.approval_id = ac.approval_id
        LEFT JOIN mro_organizations o
          ON o.organization_id = ar.organization_id
        WHERE LOWER(TRIM(COALESCE(ac.verification_status, ''))) = 'verified'
    """)

    def map_family(value):
        value = str(value or "").upper()
        if any(x in value for x in ["A320", "A321", "A319"]):
            return "Airbus A320 Family"
        if "737" in value:
            return "Boeing 737 Family"
        if "787" in value:
            return "Boeing 787 Family"
        if "777" in value:
            return "Boeing 777 Family"
        if "ATR 72" in value or "ATR72" in value:
            return "ATR 72 Family"
        if "DASH 8" in value or "Q400" in value:
            return "Dash 8 Family"
        return None

    evidence["mapped_family"] = (
        evidence["aircraft_type"].apply(map_family)
        if not evidence.empty else pd.Series(dtype="object")
    )

    mapped = evidence[evidence["mapped_family"].notna()].copy()
    unmapped = evidence[evidence["mapped_family"].isna()].copy()

    # Count distinct verified organisations for each family.
    provider_counts = (
        mapped.groupby("mapped_family")["organization_id"]
        .nunique().to_dict()
        if not mapped.empty else {}
    )

    fleet["verified_provider_count"] = (
        fleet["aircraft_family"].map(provider_counts).fillna(0).astype(int)
    )

    fleet["aircraft_per_verified_provider"] = fleet.apply(
        lambda r: round(r["fleet_count"] / r["verified_provider_count"], 1)
        if r["verified_provider_count"] > 0 else None,
        axis=1
    )

    def assessment(count):
        if count == 0:
            return "Insufficient verified evidence"
        if count <= 2:
            return "Limited documented provider base - investigate"
        return "Multiple documented providers"

    fleet["evidence_assessment"] = fleet["verified_provider_count"].apply(assessment)

    total_fleet = int(fleet["fleet_count"].sum()) if not fleet.empty else 0
    families_total = len(fleet)
    families_assessed = int((fleet["verified_provider_count"] > 0).sum())
    verified_providers = int(mapped["organization_id"].nunique()) if not mapped.empty else 0

    a, b, c, d = st.columns(4)
    a.metric("Scheduled fleet records", f"{total_fleet:,}")
    b.metric("Aircraft families", families_total)
    c.metric("Families with verified evidence", families_assessed)
    d.metric("Verified MRO providers", verified_providers)

    st.subheader("Fleet-to-provider dependency assessment")

    if families_assessed == 0:
        st.warning(
            "Evidence insufficient: no verified aircraft-specific MRO capability "
            "records are currently available. Provider dependency cannot yet be "
            "calculated. This does not mean maintenance capability is absent."
        )

    st.dataframe(
        fleet[[
            "manufacturer", "aircraft_family", "fleet_count",
            "verified_provider_count", "aircraft_per_verified_provider",
            "evidence_assessment"
        ]],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Aircraft per provider is a descriptive fleet-to-provider ratio, "
        "not a measure of maintenance workload, capacity, market share or shortage."
    )

    st.subheader("Provider concentration investigation")

    limited = fleet[
        (fleet["verified_provider_count"] > 0) &
        (fleet["verified_provider_count"] <= 2)
    ]

    if limited.empty:
        st.info(
            "No families currently meet the limited documented provider threshold. "
            "This may reflect missing evidence rather than broad provider availability."
        )
    else:
        st.dataframe(
            limited[[
                "aircraft_family", "fleet_count",
                "verified_provider_count", "aircraft_per_verified_provider"
            ]],
            use_container_width=True,
            hide_index=True
        )

    st.subheader("Verified evidence register")
    if evidence.empty:
        st.info("No verified capability records found.")
    else:
        st.dataframe(evidence, use_container_width=True, hide_index=True)

    st.subheader("Unmapped aircraft-type evidence")
    st.caption(
        "Verified evidence that could not be mapped to one of the currently "
        "supported fleet families. These records need manual classification."
    )
    if unmapped.empty:
        st.write("No unmapped verified records.")
    else:
        st.dataframe(unmapped, use_container_width=True, hide_index=True)

    st.subheader("Collect approval evidence")
    template_path = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed" / "mro_capability_evidence_template.csv"
    with template_path.open("rb") as f:
        st.download_button(
            "Download MRO evidence collection template",
            data=f.read(),
            file_name="mro_capability_evidence_template.csv",
            mime="text/csv"
        )

    st.markdown("""
    **Evidence collection requirements**

    1. Identify the organisation using its database organisation ID.
    2. Record the approval reference and rating.
    3. Capture the aircraft, engine or component scope from an approval schedule or MOE.
    4. Record the exact source document and evidence date.
    5. Mark a record `Verified` only after the source has been checked.

    **Interpretation:** CAR-145 approval, aircraft-specific scope, provider availability
    and maintenance capacity are different concepts. This analysis addresses documented
    scope and provider concentration only. It does not establish available maintenance slots.
    """)

'''

app = app[:start] + section + app[end:]
app_path.write_text(app, encoding="utf-8")

print("Fleet-to-MRO dependency engine installed.")
print("Evidence template created:", template)
print("Restart or refresh Streamlit to load the updated feature.")
