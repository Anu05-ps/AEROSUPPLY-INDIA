from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8")

app = app.replace(
    '["Executive Overview", "Fleet Intelligence", "MRO Ecosystem", "Data Quality"]',
    '["Executive Overview", "Fleet Intelligence", "MRO Ecosystem", "Register Changes", "Data Quality"]'
)

app = app.replace(
    'div[data-testid="stMetricLabel"] {color: #b8c9dc;}',
    'div[data-testid="stMetricLabel"] {color: #ffffff !important;}'
)

section = '''
# DGCA Register Changes
elif page == "Register Changes":
    st.header("DGCA Register Intelligence")
    st.write("Comparison of the historical 2024 and current 2026 CAR-145 registers.")

    data_dir = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed"
    comparison_file = data_dir / "mro_register_comparison_2024_2026.csv"
    review_file = data_dir / "name_match_manual_review.csv"

    if not comparison_file.exists():
        st.warning("Comparison CSV not found. Run src/compare_dgca_registers.py first.")
    else:
        comparison = pd.read_csv(comparison_file).fillna("")
        status_counts = comparison["status"].value_counts()

        continuing = int(status_counts.get("Continuing", 0))
        potentially_new = int(status_counts.get("Potentially new in 2026 - verify", 0))
        potentially_absent = int(status_counts.get("Potentially absent in 2026 - verify", 0))

        a, b, c = st.columns(3)
        a.metric("Continuing matches", continuing)
        b.metric("Potentially new", potentially_new)
        c.metric("Potentially absent", potentially_absent)

        st.subheader("Register comparison")
        chart = status_counts.rename_axis("Classification").reset_index(name="Records")
        fig = px.bar(chart, x="Classification", y="Records",
                     title="2024–2026 register comparison")
        st.plotly_chart(fig, use_container_width=True)

        selected_status = st.selectbox(
            "Filter records",
            ["All"] + comparison["status"].unique().tolist()
        )
        display = comparison
        if selected_status != "All":
            display = comparison[comparison["status"] == selected_status]

        st.dataframe(display, use_container_width=True, hide_index=True)

        st.subheader("Name matching review")
        if review_file.exists():
            review = pd.read_csv(review_file).fillna("")
            st.metric("Manual review candidates", len(review))
            st.dataframe(review, use_container_width=True, hide_index=True)
        else:
            st.info("No manual-review file was found.")

        st.warning(
            "These classifications compare register entries only. "
            "They do not prove that an organisation started, ceased, or lost operations. "
            "Potential changes require manual verification."
        )

'''

if "# DGCA Register Changes" not in app:
    marker = "# Data Quality"
    if marker not in app:
        raise RuntimeError("Could not locate Data Quality section in app.py")
    app = app.replace(marker, section + marker)

path.write_text(app, encoding="utf-8")
print("Updated app.py with DGCA Register Changes page and improved KPI contrast.")
