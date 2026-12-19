from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8")

old_nav = '["Executive Overview", "Fleet Intelligence", "MRO Ecosystem", "Register Changes", "Data Quality"]'
new_nav = '["Executive Overview", "Fleet Intelligence", "MRO Ecosystem", "MRO Geographic Intelligence", "Register Changes", "Data Quality"]'

if new_nav not in app:
    if old_nav not in app:
        raise RuntimeError("Navigation list not found. No changes made.")
    app = app.replace(old_nav, new_nav)

section = '''
# MRO Geographic Intelligence
elif page == "MRO Geographic Intelligence":
    st.header("MRO Geographic Intelligence")
    st.write("Explore the recorded geographic distribution of DGCA-listed organisations.")

    locations = load_data("""
        SELECT organization_id, organization_name, city, state,
               dgca_region, postal_code, organization_type
        FROM mro_organizations
        ORDER BY state, city, organization_name
    """)

    locations = locations.fillna("")
    locations["state"] = locations["state"].replace("", "Unverified")
    locations["dgca_region"] = locations["dgca_region"].replace("", "Unspecified")
    locations["city"] = locations["city"].replace("", "Unverified")

    f1, f2 = st.columns(2)
    with f1:
        region_options = ["All"] + sorted(locations["dgca_region"].unique().tolist())
        chosen_region = st.selectbox("DGCA region", region_options)
    with f2:
        state_options = ["All"] + sorted(locations["state"].unique().tolist())
        chosen_state = st.selectbox("Recorded state", state_options)

    filtered = locations.copy()
    if chosen_region != "All":
        filtered = filtered[filtered["dgca_region"] == chosen_region]
    if chosen_state != "All":
        filtered = filtered[filtered["state"] == chosen_state]

    a, b, c = st.columns(3)
    a.metric("Organisations in selection", len(filtered))
    b.metric("States represented", filtered["state"].nunique())
    c.metric("Cities recorded", filtered["city"].nunique())

    st.subheader("Organisation distribution by state")
    state_counts = (
        filtered.groupby("state", as_index=False)
        .size()
        .rename(columns={"size": "organisation_count"})
        .sort_values("organisation_count", ascending=False)
    )

    fig = px.bar(
        state_counts.sort_values("organisation_count"),
        x="organisation_count", y="state",
        orientation="h", title="Recorded organisations by state",
        labels={"organisation_count": "Organisations", "state": "State"}
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Organisation distribution by DGCA region")
    region_counts = (
        filtered.groupby("dgca_region", as_index=False)
        .size()
        .rename(columns={"size": "organisation_count"})
        .sort_values("organisation_count", ascending=False)
    )
    st.dataframe(region_counts, use_container_width=True, hide_index=True)

    st.subheader("Organisation directory")
    st.dataframe(
        filtered[["organization_name", "city", "state", "dgca_region", "postal_code"]],
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "Some location fields are proposed or pending verification. "
        "This analysis shows recorded register locations, not confirmed operating "
        "facilities, maintenance capacity, or geographic service coverage."
    )

'''

if "# MRO Geographic Intelligence" not in app:
    marker = "# DGCA Register Changes"
    if marker not in app:
        raise RuntimeError("Register Changes section not found. No changes made.")
    app = app.replace(marker, section + marker)

path.write_text(app, encoding="utf-8")
print("MRO Geographic Intelligence page added successfully.")
