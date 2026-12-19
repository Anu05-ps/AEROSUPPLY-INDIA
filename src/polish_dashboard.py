from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8")

app = app.replace(
    'div[data-testid="stMetricLabel"] {color: #ffffff !important;}',
    '''
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] p {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] div {
        color: #ffffff !important;
    }
    '''
)

app = app.replace(
    'filtered.sort_values("aircraft_count", ascending=True),',
    'filtered.nlargest(15, "aircraft_count").sort_values("aircraft_count", ascending=True),'
)

app = app.replace(
    'st.plotly_chart(fig, use_container_width=True)\n\n    st.subheader("Aircraft type details")',
    'st.plotly_chart(fig, use_container_width=True)\n        st.caption("Showing the top 15 aircraft families. Complete data is available below.")\n\n    st.subheader("Aircraft type details")'
)

path.write_text(app, encoding="utf-8")
print("Visual improvements applied.")
