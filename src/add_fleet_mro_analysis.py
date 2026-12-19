from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8")

old_nav = '"MRO Geographic Intelligence", "Register Changes"'
new_nav = '"MRO Geographic Intelligence", "Fleet-MRO Evidence Analysis", "Register Changes"'

if new_nav not in app:
    if old_nav not in app:
        raise RuntimeError("Could not find navigation entry. No changes made.")
    app = app.replace(old_nav, new_nav)

section = '''
# Fleet-MRO Evidence Analysis
elif page == "Fleet-MRO Evidence Analysis":
    st.header("Fleet-to-MRO Capability Evidence")
    st.write(
        "Compare aircraft fleet composition with aircraft-specific maintenance "
        "capability evidence recorded in the database."
    )

    fleet = load_data("""
        SELECT category, manufacturer, aircraft_family,
               SUM(aircraft_count) AS aircraft_count
        FROM v_fleet_aircraft_family
        GROUP BY category, manufacturer, aircraft_family
        ORDER BY aircraft_count DESC
    """)

    evidence = load_data("""
        SELECT organization_id, aircraft_type, engine_type,
               component_name, maintenance_scope, base_or_line,
               verification_status, evidence_source
        FROM mro_capability_evidence
        WHERE COALESCE(TRIM(aircraft_type), '') <> ''
        UNION ALL
        SELECT ar.organization_id, ac.aircraft_type, ac.engine_type,
               ac.component_name, ac.limitation AS maintenance_scope,
               NULL AS base_or_line, ac.verification_status,
               ac.evidence_text AS evidence_source
        FROM approval_capabilities ac
        JOIN approval_records ar ON ar.approval_id = ac.approval_id
        WHERE COALESCE(TRIM(ac.aircraft_type), '') <> ''
    """)

    total_aircraft = int(fleet["aircraft_count"].sum()) if not fleet.empty else 0
    evidence_count = len(evidence)
    verified_count = (
        int(evidence["verification_status"].astype(str).str.strip().str.lower()
            .eq("verified").sum()) if not evidence.empty else 0
    )
    org_count = (
        int(evidence["organization_id"].nunique()) if not evidence.empty else 0
    )

    a, b, c, d = st.columns(4)
    a.metric("Fleet records", f"{total_aircraft:,}")
    b.metric("Capability evidence records", f"{evidence_count:,}")
    c.metric("Verified evidence records", f"{verified_count:,}")
    d.metric("Organisations with evidence", f"{org_count:,}")

    st.subheader("Fleet aircraft-family profile")
    if not fleet.empty:
        fig = px.bar(
            fleet.sort_values("aircraft_count", ascending=True),
            x="aircraft_count", y="aircraft_family",
            color="manufacturer", orientation="h",
            title="Aircraft families represented in the fleet",
            labels={"aircraft_count": "Aircraft", "aircraft_family": "Aircraft family"}
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Documented aircraft-specific capability evidence")

    if evidence.empty:
        st.warning(
            "No aircraft-specific capability evidence is currently recorded. "
            "MRO coverage cannot yet be established from the available database."
        )
    else:
        st.dataframe(evidence, use_container_width=True, hide_index=True)

        status_counts = (
            evidence.groupby("verification_status", dropna=False)
            .size().reset_index(name="records")
        )
        fig = px.bar(
            status_counts, x="verification_status", y="records",
            title="Capability evidence by verification status"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Analytical interpretation")
    st.markdown("""
    - Fleet composition represents aircraft records in the fleet dataset.
    - Capability evidence represents recorded organisation-specific maintenance scope.
    - A missing evidence record means **coverage is undocumented in this database**,
      not that maintenance capability is absent.
    - Aircraft-family groupings do not automatically establish approval coverage
      for every aircraft variant.
    - Verified capability, available maintenance capacity, and actual service
      availability are separate questions.
    """)

    st.info(
        "Next research requirement: collect and verify CAR-145 approval schedules, "
        "MOE ratings, aircraft types, engine types, component scopes and limitations."
    )

'''

if "# Fleet-MRO Evidence Analysis" not in app:
    marker = "# Data Quality"
    if marker not in app:
        raise RuntimeError("Could not locate Data Quality section. No changes made.")
    app = app.replace(marker, section + marker)

path.write_text(app, encoding="utf-8")
print("Fleet-MRO Evidence Analysis page added successfully.")
