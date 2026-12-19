from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8")

start = app.find("# Fleet-MRO Evidence Analysis")
end = app.find("# Data Quality", start)

if start == -1 or end == -1:
    raise RuntimeError("Could not locate the affected section. File not changed.")

section = '''
# Fleet-MRO Evidence Analysis
elif page == "Fleet-MRO Evidence Analysis":
    st.header("Fleet-to-MRO Capability Dependency Intelligence")
    st.write("Analyse scheduled aircraft fleet against verified Indian DGCA maintenance approvals.")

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
               e.approval_authority, e.approval_country,
               e.approval_validity_date, e.evidence_url,
               e.verification_status
        FROM mro_capability_evidence e
        LEFT JOIN mro_organizations o
          ON o.organization_id = e.organization_id
        WHERE LOWER(TRIM(COALESCE(e.verification_status, ''))) = 'verified'
          AND LOWER(TRIM(COALESCE(e.approval_authority, ''))) = 'dgca'
          AND LOWER(TRIM(COALESCE(e.approval_country, ''))) = 'india'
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

    provider_counts = (
        mapped.groupby("mapped_family")["organization_id"].nunique().to_dict()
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

    fleet["assessment"] = fleet["verified_provider_count"].apply(
        lambda n: "Insufficient evidence" if n == 0
        else "Limited documented providers - investigate" if n <= 2
        else "Multiple documented providers"
    )

    a, b, c, d = st.columns(4)
    a.metric("Scheduled fleet", f"{int(fleet['fleet_count'].sum()):,}")
    b.metric("Aircraft families", len(fleet))
    c.metric("Families with verified evidence",
             int((fleet["verified_provider_count"] > 0).sum()))
    d.metric("Verified DGCA providers",
             int(mapped["organization_id"].nunique()) if not mapped.empty else 0)

    st.subheader("Fleet-to-MRO dependency assessment")
    if evidence.empty:
        st.warning(
            "No verified Indian DGCA aircraft-specific capability evidence found. "
            "Provider dependency cannot yet be established."
        )

    st.dataframe(fleet, use_container_width=True, hide_index=True)

    st.caption(
        "Aircraft per provider is a descriptive ratio, not maintenance capacity, "
        "available slots, workload or market share."
    )

    st.subheader("Verified Indian DGCA evidence")
    if evidence.empty:
        st.info("No verified domestic evidence records are currently available.")
    else:
        st.dataframe(evidence, use_container_width=True, hide_index=True)

    st.subheader("Unmapped aircraft evidence")
    if unmapped.empty:
        st.write("No unmapped evidence records.")
    else:
        st.dataframe(unmapped, use_container_width=True, hide_index=True)

    st.subheader("Evidence collection")
    template_path = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed" / "mro_capability_evidence_template.csv"
    if template_path.exists():
        with template_path.open("rb") as f:
            st.download_button(
                "Download evidence collection template",
                data=f.read(),
                file_name="mro_capability_evidence_template.csv",
                mime="text/csv"
            )

    st.info(
        "Only verified Indian DGCA evidence is counted in this domestic analysis. "
        "International approvals must be analysed separately."
    )

'''

app = app[:start] + section + app[end:]
compile(app, str(path), "exec")
path.write_text(app, encoding="utf-8")
print("Repair successful. app.py syntax is valid.")
