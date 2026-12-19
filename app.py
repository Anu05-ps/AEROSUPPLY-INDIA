from pathlib import Path
import sys
import pandas as pd
import streamlit as st
import plotly.express as px
from sqlalchemy import text

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from db_connection import engine

st.set_page_config(
    page_title="AEROSUPPLY INDIA | Fleet Intelligence",
    page_icon="✈️",
    layout="wide"
)

# ─────────────────────────────  STYLES  ─────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&display=swap');
:root{--bg:#0b0d10;--panel:#14191f;--panel2:#1a2026;--line:#2a323b;--line2:#35414d;
      --text:#edf1f5;--muted:#8995a2;--orange:#f0a34a;--blue:#6e9fc4;--green:#69b99b;--red:#d17d79;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp,[data-testid="stAppViewContainer"]{background:var(--bg);color:var(--text)}
[data-testid="stHeader"]{background:#0b0d10}
.block-container{max-width:1600px;padding:1.2rem 2rem 2.5rem}
h1,h2,h3,h4,p,label,span,li{color:var(--text)}
h1{font-size:1.7rem!important;font-weight:700!important;letter-spacing:-.03em}
h2{font-size:1.45rem!important;font-weight:700!important;letter-spacing:-.02em}
h3{font-size:1rem!important;font-weight:650!important}
[data-testid="stCaptionContainer"]{color:var(--muted)!important}
#MainMenu,footer{visibility:hidden}
hr{border-color:var(--line)!important}

/* Sidebar */
[data-testid="stSidebar"]{background:#101317;border-right:1px solid var(--line);min-width:245px}
[data-testid="stSidebar"] *{color:var(--text)}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:var(--muted)}
[data-testid="stSidebar"] [role="radiogroup"]{gap:.25rem}
[data-testid="stSidebar"] [role="radiogroup"] label{border:1px solid transparent;border-radius:8px;padding:.55rem .7rem;margin:1px 0}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#1c232a;border-color:#303a45}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#252e38;border-color:#3b4855}

/* Top bar */
.aero-topbar{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding:.35rem 0 1.1rem;margin-bottom:1.5rem}
.aero-brand{display:flex;align-items:center;gap:.7rem}
.aero-mark{width:36px;height:36px;display:grid;place-items:center;background:#202832;border:1px solid #3a4652;border-radius:9px;font-size:1.1rem}
.aero-name{font-size:1rem;font-weight:800;letter-spacing:.08em}
.aero-product{font-size:.68rem;color:var(--muted);letter-spacing:.08em;margin-top:3px}
.aero-live{font:500 .68rem 'DM Mono',monospace;color:#9bd9ba;background:#14271f;border:1px solid #28513f;border-radius:20px;padding:.35rem .7rem;letter-spacing:.06em}
.eyebrow{font:500 .68rem 'DM Mono',monospace;color:var(--orange);letter-spacing:.14em;margin-bottom:.35rem}
.page-sub{color:#aab4bf;font-size:.92rem;margin:-.2rem 0 1.3rem}

/* Section headings */
.section-head{display:flex;align-items:center;gap:.6rem;margin:1.8rem 0 .3rem}
.section-head:before{content:"";width:4px;height:18px;border-radius:2px;background:var(--orange)}
.section-head span{font-size:1.02rem;font-weight:700;letter-spacing:-.01em}
.section-sub{color:var(--muted);font-size:.8rem;margin:0 0 .7rem 1rem}

/* Metric cards */
[data-testid="stMetric"]{background:linear-gradient(145deg,#1a2026,#13171c);border:1px solid var(--line);
  border-left:3px solid var(--orange);border-radius:10px;padding:.95rem 1.1rem;min-height:104px}
[data-testid="stMetricLabel"] p{color:#9ba6b2!important;font-size:.72rem!important;font-weight:600!important;
  text-transform:uppercase;letter-spacing:.08em}
[data-testid="stMetricValue"]{color:#f4f6f8!important;font-size:1.75rem!important;font-weight:700!important;
  font-family:'DM Sans',sans-serif}

/* Bordered panels (charts / tables) */
[class*="st-key-panel_"]{background:var(--panel);border:1px solid var(--line2)!important;border-radius:12px;
  padding:.9rem 1rem .6rem;box-shadow:0 6px 18px rgba(0,0,0,.25)}
.panel-title{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:.5rem}
.panel-title b{font-size:.92rem;font-weight:650;color:#f4f6f8}
.panel-title i{font:500 .68rem 'DM Mono',monospace;color:var(--muted);font-style:normal;letter-spacing:.06em}
[data-testid="stDataFrame"]{border:1px solid var(--line2);border-radius:8px;overflow:hidden}

/* Callouts */
.callout{display:flex;gap:.85rem;align-items:flex-start;border:1px solid var(--line2);border-left-width:4px;
  border-radius:10px;padding:.85rem 1.05rem;margin:1rem 0 .4rem;background:#171d23}
.callout-icon{flex:0 0 26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:.8rem;font-weight:800}
.callout-title{font:600 .68rem 'DM Mono',monospace;letter-spacing:.12em;text-transform:uppercase;margin-bottom:.2rem}
.callout-text{color:#d5dde5;font-size:.87rem;line-height:1.55}
.callout.info{background:#15232d;border-color:#2f4d62;border-left-color:var(--blue)}
.callout.info .callout-icon{background:#1f3a4d;color:var(--blue)} .callout.info .callout-title{color:var(--blue)}
.callout.warning{background:#27201a;border-color:#5f4527;border-left-color:var(--orange)}
.callout.warning .callout-icon{background:#46341d;color:var(--orange)} .callout.warning .callout-title{color:var(--orange)}
.callout.error{background:#2a191c;border-color:#5f3338;border-left-color:var(--red)}
.callout.error .callout-icon{background:#4a2428;color:var(--red)} .callout.error .callout-title{color:var(--red)}
.callout.success{background:#16261e;border-color:#2c5440;border-left-color:var(--green)}
.callout.success .callout-icon{background:#1f4231;color:var(--green)} .callout.success .callout-title{color:var(--green)}

/* Network snapshot + stat cards */
.snap-card,.stat-card{background:linear-gradient(145deg,#1a2026,#13171c);border:1px solid var(--line2);
  border-radius:12px;padding:1rem 1.1rem;margin-bottom:.8rem}
.snap-title,.stat-label{font:500 .66rem 'DM Mono',monospace;color:var(--muted);letter-spacing:.14em;text-transform:uppercase;margin-bottom:.6rem}
.snap-row{margin-bottom:.7rem}
.snap-top{display:flex;justify-content:space-between;font-size:.82rem;color:#cbd4dd;margin-bottom:.28rem}
.snap-top b{color:var(--orange);font:600 .82rem 'DM Mono',monospace}
.snap-bar{height:5px;background:#252e38;border-radius:3px;overflow:hidden}
.snap-bar div{height:100%;background:linear-gradient(90deg,#c9843a,#f0a34a);border-radius:3px}
.stat-value{font-size:2rem;font-weight:700;line-height:1.1}
.stat-value.accent{color:var(--orange)}
.stat-note{color:var(--muted);font-size:.74rem;margin-top:.35rem;line-height:1.45}

/* Controls */
.stButton>button,.stDownloadButton>button{background:#252e38;color:#f4f6f8;border:1px solid #3b4855;border-radius:7px;font-weight:600}
.stButton>button:hover,.stDownloadButton>button:hover{background:#354351;border-color:#657587;color:white}
[data-testid="stSelectbox"]>div,[data-testid="stMultiSelect"]>div,[data-testid="stFileUploader"]{background:var(--panel);border-color:var(--line)}
[data-testid="stExpander"]{border:1px solid var(--line);border-radius:9px}
@media(max-width:850px){.block-container{padding:1rem .8rem 2rem}.aero-live{display:none}}
</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = ["#f0a34a", "#6e9fc4", "#69b99b", "#9a88c6", "#d17d79", "#8d9aa8"]

# ─────────────────────────────  HELPERS  ─────────────────────────────
_panel_n = [0]


def panel():
    """Bordered card container (styled through the st-key-panel_ CSS class)."""
    _panel_n[0] += 1
    return st.container(border=True, key=f"panel_{_panel_n[0]}")


def page_header(eyebrow, title, subtitle):
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.header(title)
    st.markdown(f'<div class="page-sub">{subtitle}</div>', unsafe_allow_html=True)


def section(title, sub=None):
    html = f'<div class="section-head"><span>{title}</span></div>'
    if sub:
        html += f'<div class="section-sub">{sub}</div>'
    st.markdown(html, unsafe_allow_html=True)


def callout(kind, text, title=None):
    icons = {"info": "i", "warning": "!", "error": "✕", "success": "✓"}
    titles = {"info": "Interpretation", "warning": "Data caution", "error": "Error", "success": "Verified"}
    st.markdown(
        f'<div class="callout {kind}"><div class="callout-icon">{icons[kind]}</div>'
        f'<div><div class="callout-title">{title or titles[kind]}</div>'
        f'<div class="callout-text">{text}</div></div></div>',
        unsafe_allow_html=True
    )


def render_chart(fig, height=380, title_in_panel=True, **kwargs):
    """Plotly chart inside a dark card with consistent styling."""
    first = fig.data[0].type if len(fig.data) else ""
    chart_title = fig.layout.title.text if fig.layout.title and fig.layout.title.text else None
    fig.update_layout(
        title=None,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color="#e6edf3", size=12),
        height=height,
        hoverlabel=dict(bgcolor="#27313b", bordercolor="#536273",
                        font=dict(color="#ffffff", family="DM Sans, sans-serif")),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#cbd4dd", size=11)),
    )
    if first == "scattergeo":
        fig.update_layout(margin=dict(l=0, r=0, t=6, b=0))
    elif first == "pie":
        fig.update_layout(margin=dict(l=10, r=10, t=10, b=10),
                          legend=dict(orientation="h", y=-0.08, x=0.5, xanchor="center",
                                      bgcolor="rgba(0,0,0,0)", font=dict(color="#cbd4dd", size=11)))
        fig.update_traces(textposition="inside", textinfo="percent", textfont_size=12,
                          marker_line_color="#14191f", marker_line_width=2,
                          selector=dict(type="pie"))
    else:
        horizontal = getattr(fig.data[0], "orientation", None) == "h"
        fig.update_layout(margin=dict(l=10, r=24, t=10, b=10))
        fig.update_xaxes(color="#aab6c2", linecolor="#46515d", zeroline=False,
                         showgrid=horizontal, gridcolor="#26303a", title_font_size=11,
                         tickfont=dict(color="#c7d1da", size=12),
                         title_font=dict(color="#e2e8ee", size=12), automargin=True)
        fig.update_yaxes(color="#aab6c2", linecolor="#46515d", zeroline=False,
                         showgrid=not horizontal, gridcolor="#26303a", title_font_size=11,
                         tickfont=dict(color="#c7d1da", size=12),
                         title_font=dict(color="#e2e8ee", size=12), automargin=True)
        for t in fig.data:
            if t.type == "bar":
                t.update(marker_line_width=0, cliponaxis=False, textposition="outside",
                         textfont=dict(color="#cbd4dd", size=11),
                         texttemplate="%{x:,}" if t.orientation == "h" else "%{y:,}")
    kwargs.setdefault("config", {"displayModeBar": False})
    kwargs.setdefault("width", "stretch")
    with panel():
        if chart_title and title_in_panel:
            st.markdown(f'<div class="panel-title"><b>{chart_title}</b></div>', unsafe_allow_html=True)
        return st.plotly_chart(fig, **kwargs)


_ACRONYMS = {"Dgca": "DGCA", "Mro": "MRO", "Url": "URL", "Id": "ID", "Car": "CAR", "Ppt": "PPT"}


def _label(col):
    words = str(col).replace("_", " ").strip().title().split()
    return " ".join(_ACRONYMS.get(w, w) for w in words)


def render_table(data, title=None, max_height=420, **kwargs):
    """Dataframe inside a dark card with readable headers and number formats."""
    if data is None or data.empty:
        with panel():
            if title:
                st.markdown(f'<div class="panel-title"><b>{title}</b></div>', unsafe_allow_html=True)
            st.caption("No records to display.")
        return
    cfg = {}
    for col in data.columns:
        low = str(col).lower()
        if "url" in low:
            cfg[col] = st.column_config.LinkColumn(_label(col), display_text="Open ↗")
        elif pd.api.types.is_bool_dtype(data[col]):
            cfg[col] = st.column_config.CheckboxColumn(_label(col))
        elif pd.api.types.is_integer_dtype(data[col]):
            cfg[col] = st.column_config.NumberColumn(_label(col), format="%d")
        elif pd.api.types.is_float_dtype(data[col]):
            cfg[col] = st.column_config.NumberColumn(_label(col), format="%.1f")
        else:
            cfg[col] = st.column_config.TextColumn(_label(col))
    height = int(min(max_height, 44 + 35 * len(data)))
    kwargs.setdefault("width", "stretch")
    kwargs.setdefault("hide_index", True)
    with panel():
        st.markdown(
            f'<div class="panel-title"><b>{title or ""}</b><i>{len(data):,} ROWS · {len(data.columns)} COLUMNS</i></div>',
            unsafe_allow_html=True
        )
        return st.dataframe(data, column_config=cfg, height=height, **kwargs)


def load_data(query):
    with engine.connect() as conn:
        return pd.read_sql_query(text(query), conn)


def top_n_other(df, name_col, val_col, n=8):
    """Group the long tail of a distribution into 'Other' for cleaner donuts."""
    df = df.sort_values(val_col, ascending=False)
    if len(df) <= n:
        return df
    head, tail = df.head(n), df.iloc[n:]
    other = pd.DataFrame({name_col: ["Other"], val_col: [tail[val_col].sum()]})
    return pd.concat([head[[name_col, val_col]], other], ignore_index=True)


STATE_COORDINATES = {
    "Andhra Pradesh": (15.9129, 79.7400), "Arunachal Pradesh": (28.2180, 94.7278),
    "Assam": (26.2006, 92.9376), "Bihar": (25.0961, 85.3131),
    "Chhattisgarh": (21.2787, 81.8661), "Goa": (15.2993, 74.1240),
    "Gujarat": (22.2587, 71.1924), "Haryana": (29.0588, 76.0856),
    "Himachal Pradesh": (31.1048, 77.1734), "Jharkhand": (23.6102, 85.2799),
    "Karnataka": (15.3173, 75.7139), "Kerala": (10.8505, 76.2711),
    "Madhya Pradesh": (22.9734, 78.6569), "Maharashtra": (19.7515, 75.7139),
    "Manipur": (24.6637, 93.9063), "Meghalaya": (25.4670, 91.3662),
    "Mizoram": (23.1645, 92.9376), "Nagaland": (26.1584, 94.5624),
    "Odisha": (20.9517, 85.0985), "Punjab": (31.1471, 75.3412),
    "Rajasthan": (27.0238, 74.2179), "Sikkim": (27.5330, 88.5122),
    "Tamil Nadu": (11.1271, 78.6569), "Telangana": (18.1124, 79.0193),
    "Tripura": (23.9408, 91.9882), "Uttar Pradesh": (26.8467, 80.9462),
    "Uttarakhand": (30.0668, 79.0193), "West Bengal": (22.9868, 87.8550),
    "Delhi": (28.6139, 77.2090), "Jammu and Kashmir": (33.7782, 76.5762),
    "Ladakh": (34.1526, 77.5771), "Puducherry": (11.9416, 79.8083),
    "Chandigarh": (30.7333, 76.7794),
}


def state_map_data(df):
    out = df.groupby("state", as_index=False).size().rename(columns={"size": "organisation_count"})
    out["latitude"] = out["state"].map(lambda s: STATE_COORDINATES.get(s, (None, None))[0])
    out["longitude"] = out["state"].map(lambda s: STATE_COORDINATES.get(s, (None, None))[1])
    return out.dropna(subset=["latitude", "longitude"])


def build_state_map(map_data, height=470, size_max=34):
    fig = px.scatter_geo(
        map_data, lat="latitude", lon="longitude",
        size="organisation_count", color="organisation_count", hover_name="state",
        hover_data={"organisation_count": True, "latitude": False, "longitude": False},
        size_max=size_max,
        color_continuous_scale=["#4a6178", "#e19a45", "#f7d08f"],
        projection="mercator"
    )
    fig.update_geos(
        scope="asia", center={"lat": 22.5, "lon": 82},
        projection_type="mercator", projection_scale=4.5,
        showcountries=True, countrycolor="#61717e", countrywidth=1,
        showland=True, landcolor="#202a31",
        showocean=True, oceancolor="#10161b",
        showcoastlines=True, coastlinecolor="#7c8b96",
        bgcolor="rgba(0,0,0,0)",
        lataxis_range=[5, 38], lonaxis_range=[67, 98]
    )
    fig.update_traces(marker=dict(line=dict(width=1.2, color="#d7e0e6"), opacity=0.94))
    fig.update_layout(coloraxis_colorbar=dict(
        title=dict(text="Organisations", font=dict(color="#e2e8ee", size=11)),
        tickfont=dict(color="#d0d9e0", size=11), thickness=12, len=0.62,
        outlinewidth=0, bgcolor="rgba(16,22,27,0.72)"
    ))
    return fig


# ─────────────────────────────  TOP BAR + DATA  ─────────────────────────────
st.markdown("""
<div class="aero-topbar">
 <div class="aero-brand"><div class="aero-mark">✈</div><div>
  <div class="aero-name">AEROSUPPLY <span style="color:#f0a34a">INDIA</span></div>
  <div class="aero-product">FLEET &amp; MAINTENANCE NETWORK INTELLIGENCE</div>
 </div></div>
 <div class="aero-live">● DATA WORKSPACE &nbsp; / &nbsp; INDIA</div>
</div>
""", unsafe_allow_html=True)

try:
    fleet_total = int(load_data("SELECT COUNT(*) AS n FROM fleet_aircraft").iloc[0]["n"])
    scheduled_total = int(load_data("SELECT COUNT(*) AS n FROM fleet_aircraft WHERE LOWER(TRIM(category)) = 'scheduled'").iloc[0]["n"])
    mro_total = int(load_data("SELECT COUNT(*) AS n FROM mro_organizations").iloc[0]["n"])
    approval_total = int(load_data("SELECT COUNT(*) AS n FROM approval_records").iloc[0]["n"])
    capability_total = int(load_data("SELECT COUNT(*) AS n FROM mro_capability_evidence").iloc[0]["n"])

    fleet_overview = load_data("SELECT * FROM v_fleet_overview ORDER BY aircraft_count DESC")
    manufacturer = load_data("""
        SELECT manufacturer, COUNT(*)::integer AS aircraft_count
        FROM fleet_aircraft
        WHERE LOWER(TRIM(category)) = 'scheduled'
        GROUP BY manufacturer
        ORDER BY aircraft_count DESC
    """)
    families = load_data("""
    SELECT
        LOWER(TRIM(category)) AS category,
        CASE
            WHEN UPPER(aircraft_model) LIKE '%A319%'
              OR UPPER(aircraft_model) LIKE '%A320%'
              OR UPPER(aircraft_model) LIKE '%A321%'
                THEN 'Airbus A320 Family'
            WHEN UPPER(aircraft_model) LIKE '%737%'
                THEN 'Boeing 737 Family'
            WHEN UPPER(aircraft_model) LIKE '%787%'
                THEN 'Boeing 787 Family'
            WHEN UPPER(aircraft_model) LIKE '%777%'
                THEN 'Boeing 777 Family'
            WHEN UPPER(aircraft_model) LIKE '%Q400%'
              OR UPPER(aircraft_model) LIKE '%DASH 8%'
                THEN 'Dash 8 Family'
            ELSE COALESCE(NULLIF(TRIM(manufacturer), ''), 'Other')
        END AS aircraft_family,
        COALESCE(NULLIF(TRIM(manufacturer), ''), 'Other') AS manufacturer,
        COUNT(*)::integer AS aircraft_count
    FROM fleet_aircraft
    GROUP BY 1, 2, 3
    ORDER BY aircraft_count DESC
""")
    aircraft_types = load_data("SELECT * FROM v_fleet_aircraft_type ORDER BY aircraft_count DESC")
    regions = load_data("SELECT * FROM v_mro_region_distribution ORDER BY organisation_count DESC")
    states = load_data("SELECT * FROM v_mro_state_distribution ORDER BY organisation_count DESC")
    approvals = load_data("SELECT * FROM v_mro_approval_summary")
    quality = load_data("SELECT * FROM v_mro_data_quality")

    state_quality = load_data("""
        SELECT
            COUNT(*) FILTER (
                WHERE state IS NOT NULL AND TRIM(state) <> ''
                  AND LOWER(TRIM(state)) NOT IN ('[needs review]', 'unverified')
            )::integer AS state_assigned,
            COUNT(*) FILTER (
                WHERE state IS NULL OR TRIM(state) = ''
                   OR LOWER(TRIM(state)) IN ('[needs review]', 'unverified')
            )::integer AS state_unresolved
        FROM mro_organizations
    """).iloc[0]
    approval_verification = load_data("""
        SELECT verification_status, COUNT(*)::integer AS record_count
        FROM approval_records
        GROUP BY verification_status
        ORDER BY record_count DESC
    """)
    fleet_age = load_data("""
        WITH classified AS (
            SELECT
                CASE
                    WHEN year_of_manufacture IS NULL THEN 'Unknown'
                    WHEN 2026 - year_of_manufacture BETWEEN 0 AND 5 THEN '0–5 years'
                    WHEN 2026 - year_of_manufacture BETWEEN 6 AND 10 THEN '6–10 years'
                    WHEN 2026 - year_of_manufacture BETWEEN 11 AND 15 THEN '11–15 years'
                    WHEN 2026 - year_of_manufacture BETWEEN 16 AND 20 THEN '16–20 years'
                    WHEN 2026 - year_of_manufacture > 20 THEN 'Over 20 years'
                    ELSE 'Future manufacture year'
                END AS age_band,
                CASE
                    WHEN year_of_manufacture IS NULL THEN 6
                    WHEN 2026 - year_of_manufacture BETWEEN 0 AND 5 THEN 1
                    WHEN 2026 - year_of_manufacture BETWEEN 6 AND 10 THEN 2
                    WHEN 2026 - year_of_manufacture BETWEEN 11 AND 15 THEN 3
                    WHEN 2026 - year_of_manufacture BETWEEN 16 AND 20 THEN 4
                    WHEN 2026 - year_of_manufacture > 20 THEN 5
                    ELSE 7
                END AS sort_order
            FROM fleet_aircraft
            WHERE LOWER(TRIM(category)) = 'scheduled'
        )
        SELECT age_band, COUNT(*)::integer AS aircraft_count, MIN(sort_order) AS sort_order
        FROM classified
        GROUP BY age_band
        ORDER BY sort_order
    """)
    operator_distribution = load_data("""
        SELECT operator_name, COUNT(*)::integer AS aircraft_count
        FROM fleet_aircraft
        WHERE LOWER(TRIM(category)) = 'scheduled'
        GROUP BY operator_name
        ORDER BY aircraft_count DESC
    """)
except Exception as e:
    st.error("Could not load the analytics data from PostgreSQL.")
    st.exception(e)
    st.stop()

# ─────────────────────────────  SIDEBAR  ─────────────────────────────
st.sidebar.markdown("""
<div style="padding:.3rem .35rem 1.1rem">
 <div style="font-size:.66rem;letter-spacing:.16em;color:#778391;font-weight:700">WORKSPACE</div>
 <div style="font-size:1rem;font-weight:800;letter-spacing:.06em;margin-top:.3rem">AEROSUPPLY <span style="color:#f0a34a">/ IN</span></div>
 <div style="font-size:.68rem;color:#778391;margin-top:.2rem">AVIATION INTELLIGENCE</div>
</div>
""", unsafe_allow_html=True)
page_labels = {
    "Executive Overview": "▦   Overview",
    "Fleet Intelligence": "✈   Fleet intelligence",
    "MRO Ecosystem": "⌘   MRO ecosystem",
    "MRO Geographic Intelligence": "◎   MRO network map",
    "Fleet-MRO Evidence Analysis": "⇄   Capability intelligence",
    "Register Changes": "↻   Register changes",
    "Data Quality": "▤   Data quality"
}
page = st.sidebar.radio("NAVIGATION", list(page_labels.keys()), format_func=lambda x: page_labels[x])
st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style="padding:.4rem .35rem;color:#778391;font-size:.66rem;line-height:1.8">
 <b style="color:#aab4bf;letter-spacing:.1em">RESEARCH SCOPE</b><br>
 INDIA · 2024—2026<br>FLEET / MRO / APPROVAL EVIDENCE<br><br>
 <span style="color:#5d6874">RESEARCH PROTOTYPE · DATA SUBJECT TO VERIFICATION</span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────  EXECUTIVE OVERVIEW  ─────────────────────────────
if page == "Executive Overview":
    page_header("01 / SYSTEM OVERVIEW", "Executive Overview",
                "A consolidated view of India's aircraft fleet and approved maintenance organisation landscape.")

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Aircraft records", f"{fleet_total:,}")
    c2.metric("Scheduled fleet", f"{scheduled_total:,}")
    c3.metric("MRO organisations", f"{mro_total:,}")
    c4.metric("Approval records", f"{approval_total:,}")
    c5.metric("Capability evidence", f"{capability_total:,}")

    section("Live geographic view", "India MRO network · approximate state-centre locations")
    map_left, map_right = st.columns([2.25, 1], gap="large")

    overview_locations = load_data("""
        SELECT organization_id, organization_name, city, state, dgca_region
        FROM mro_organizations
    """).fillna("")
    overview_locations["state"] = overview_locations["state"].replace("", "Unresolved")
    overview_map_data = state_map_data(overview_locations)

    with map_left:
        if not overview_map_data.empty:
            render_chart(build_state_map(overview_map_data, 470), height=470)
            st.caption("Markers show approximate state-centre locations, not individual facility coordinates.")
        else:
            callout("info", "No state locations are currently available to map.", "No map data")

    with map_right:
        if not overview_map_data.empty:
            top_states_snap = overview_map_data.sort_values("organisation_count", ascending=False).head(6)
            mx = max(int(top_states_snap["organisation_count"].max()), 1)
            rows = ""
            for _, item in top_states_snap.iterrows():
                cnt = int(item["organisation_count"])
                rows += (f'<div class="snap-row"><div class="snap-top"><span>{item["state"]}</span><b>{cnt}</b></div>'
                         f'<div class="snap-bar"><div style="width:{cnt / mx * 100:.0f}%"></div></div></div>')
            st.markdown(f'<div class="snap-card"><div class="snap-title">Network snapshot · top states</div>{rows}</div>',
                        unsafe_allow_html=True)
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Registered organisations</div>'
            f'<div class="stat-value">{mro_total:,}</div>'
            f'<div class="stat-note">Listed in the current database. Not a measure of maintenance capacity.</div></div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Capability evidence</div>'
            f'<div class="stat-value accent">{capability_total:,}</div>'
            f'<div class="stat-note">Evidence records collected; verification status is assessed separately.</div></div>',
            unsafe_allow_html=True
        )

    section("Fleet composition")
    left, right = st.columns(2, gap="medium")
    with left:
        if not fleet_overview.empty:
            fig = px.pie(fleet_overview, names="category", values="aircraft_count",
                         hole=0.58, title="Aircraft by category")
            render_chart(fig, height=400)
    with right:
        if not manufacturer.empty:
            top = manufacturer.groupby("manufacturer", as_index=False)["aircraft_count"].sum()
            top = top.sort_values("aircraft_count", ascending=False).head(10)
            fig = px.bar(top, x="aircraft_count", y="manufacturer", orientation="h",
                         title="Scheduled fleet by manufacturer",
                         labels={"aircraft_count": "Aircraft", "manufacturer": ""})
            fig.update_layout(yaxis={"categoryorder": "total ascending"})
            render_chart(fig, height=400)

    section("MRO geographic distribution")
    if not regions.empty:
        fig = px.bar(regions, x="region", y="organisation_count",
                     title="Listed organisations by DGCA region",
                     labels={"region": "DGCA region", "organisation_count": "Organisations"})
        render_chart(fig, height=360)

    callout("info",
            "CAR-145 register counts indicate listed approved organisations, not their maintenance "
            "throughput, available slots, workforce, or actual capacity.")

# ─────────────────────────────  FLEET INTELLIGENCE  ─────────────────────────────
elif page == "Fleet Intelligence":
    page_header("02 / FLEET ANALYTICS", "Fleet Intelligence",
                "Explore aircraft composition, manufacturers, and aircraft-family concentration.")

    categories = ["All"] + sorted(families["category"].dropna().unique().tolist())
    f1, f2 = st.columns([1, 3])
    with f1:
        selected = st.selectbox("Fleet category", categories)

    filtered = families.copy()
    type_filtered = aircraft_types.copy()
    if selected != "All":
        filtered = filtered[filtered["category"] == selected]
        type_filtered = type_filtered[type_filtered["category"] == selected]

    total = int(filtered["aircraft_count"].sum()) if not filtered.empty else 0
    m1, m2, m3 = st.columns(3)
    m1.metric("Aircraft in selected view", f"{total:,}")
    m2.metric("Aircraft families", f"{filtered['aircraft_family'].nunique():,}")
    m3.metric("Manufacturers", f"{filtered['manufacturer'].nunique():,}")
    st.caption("The final research baseline uses the scheduled fleet (831 aircraft) from the 31 October 2026 snapshot.")

    if filtered.empty:
        callout("info", "No fleet records match the selected category.", "No data")
    else:
        section("Family and manufacturer mix")
        left, right = st.columns([1.35, 1], gap="medium")
        with left:
            fig = px.bar(
                filtered.nlargest(15, "aircraft_count").sort_values("aircraft_count", ascending=True),
                x="aircraft_count", y="aircraft_family", color="manufacturer", orientation="h",
                title="Aircraft by family · top 15",
                labels={"aircraft_count": "Aircraft", "aircraft_family": "", "manufacturer": "Manufacturer"}
            )
            fig.update_layout(legend=dict(orientation="h", y=-0.15))
            render_chart(fig, height=520)
        with right:
            maker = filtered.groupby("manufacturer", as_index=False)["aircraft_count"].sum()
            maker = top_n_other(maker, "manufacturer", "aircraft_count", 7)
            fig = px.pie(maker, names="manufacturer", values="aircraft_count",
                         hole=0.55, title="Manufacturer share")
            render_chart(fig, height=520)
        st.caption("Showing the top 15 aircraft families. Complete data is available below.")

    section("Fleet age profile", "Manufacturing year based · scheduled fleet · reference year 2026")
    age_left, age_right = st.columns([1.15, 1], gap="medium")
    with age_left:
        age_chart = px.bar(
            fleet_age, x="age_band", y="aircraft_count",
            title="Scheduled fleet by manufacturing age",
            labels={"age_band": "Manufacturing age", "aircraft_count": "Aircraft"}
        )
        render_chart(age_chart, height=360)
    with age_right:
        render_table(fleet_age.drop(columns=["sort_order"]), title="Fleet age distribution", max_height=330)
    callout("warning",
            "Manufacturing year is unavailable for 176 scheduled aircraft. Age is calculated from "
            "manufacturing year, not delivery or in-service date.")

    section("Operator concentration", "Scheduled fleet by listed operator")
    operator_top = operator_distribution.head(12).copy()
    op_chart = px.bar(
        operator_top.sort_values("aircraft_count", ascending=True),
        x="aircraft_count", y="operator_name", orientation="h",
        title="Scheduled aircraft by operator",
        labels={"aircraft_count": "Aircraft", "operator_name": ""}
    )
    render_chart(op_chart, height=420)
    render_table(operator_distribution, title="Operator distribution", max_height=420)
    callout("info",
            "Operator names reflect the fleet dataset. They do not necessarily identify aircraft owners, "
            "lessors, or MRO procurement relationships.")

    section("Aircraft type details")
    render_table(type_filtered, title="Aircraft types")
    callout("info",
            "Aircraft-family labels are analytical groupings based on recorded aircraft-type names. "
            "They do not establish MRO approval coverage.")

# ─────────────────────────────  MRO ECOSYSTEM  ─────────────────────────────
elif page == "MRO Ecosystem":
    page_header("03 / MAINTENANCE ECOSYSTEM", "MRO Ecosystem Intelligence",
                "Explore the geographic distribution and approval-register information.")

    s1, s2, s3 = st.columns(3)
    s1.metric("Historical organisations", f"{mro_total:,}")
    s2.metric("State assigned", f"{int(state_quality['state_assigned']):,}")
    s3.metric("State unresolved", f"{int(state_quality['state_unresolved']):,}")

    c1, c2 = st.columns(2, gap="medium")
    with c1:
        fig = px.bar(regions.sort_values("organisation_count"),
                     x="organisation_count", y="region", orientation="h",
                     title="Organisations by DGCA region",
                     labels={"organisation_count": "Organisations", "region": ""})
        render_chart(fig, height=440)
    with c2:
        top_states = states.sort_values("organisation_count", ascending=False).head(15).copy()
        top_states["state"] = top_states["state"].replace(
            {"Unverified": "Unresolved", "[needs review]": "Unresolved"}
        )
        fig = px.bar(top_states.sort_values("organisation_count"),
                     x="organisation_count", y="state", orientation="h",
                     title="Top 15 recorded states / unresolved",
                     labels={"organisation_count": "Organisations", "state": ""})
        render_chart(fig, height=440)

    section("Regional distribution")
    render_table(regions, title="Organisations by region")

    section("Approval record summary")
    render_table(approvals, title="Approval summary")

    callout("warning",
            "Location fields are still subject to verification. A register entry does not "
            "independently confirm current operating status or aircraft-specific capability.")

# ─────────────────────────────  MRO GEOGRAPHIC INTELLIGENCE  ─────────────────────────────
elif page == "MRO Geographic Intelligence":
    page_header("04 / GEOSPATIAL INTELLIGENCE", "MRO Geographic Intelligence",
                "Explore the recorded geographic distribution of DGCA-listed organisations.")

    locations = load_data("""
        SELECT organization_id, organization_name, city, state,
               dgca_region, postal_code, organization_type
        FROM mro_organizations
        ORDER BY state, city, organization_name
    """).fillna("")
    locations["state"] = locations["state"].replace("", "Unresolved")
    locations["dgca_region"] = locations["dgca_region"].replace("", "Unspecified")
    locations["city"] = locations["city"].replace("", "Unresolved")

    f1, f2 = st.columns(2)
    with f1:
        chosen_region = st.selectbox("DGCA region", ["All"] + sorted(locations["dgca_region"].unique().tolist()))
    with f2:
        chosen_state = st.selectbox("Recorded state", ["All"] + sorted(locations["state"].unique().tolist()))

    filtered = locations.copy()
    if chosen_region != "All":
        filtered = filtered[filtered["dgca_region"] == chosen_region]
    if chosen_state != "All":
        filtered = filtered[filtered["state"] == chosen_state]

    a, b, c, d = st.columns(4)
    a.metric("Organisations in selection", f"{len(filtered):,}")
    b.metric("States represented", f"{filtered['state'].nunique():,}")
    c.metric("State assigned", f"{int(state_quality['state_assigned']):,}")
    d.metric("State unresolved", f"{int(state_quality['state_unresolved']):,}")

    section("India | MRO geographic network",
            "Marker size represents the number of recorded organisations. Locations are approximate state-centre coordinates.")
    map_data = state_map_data(filtered)
    if not map_data.empty:
        render_chart(build_state_map(map_data, 570, 30), height=570)
    else:
        callout("info", "No mapped state locations are available for the selected filters.", "No map data")
    st.caption("State-centre markers are geographic approximations, not the locations of individual MRO facilities.")

    section("Distribution")
    state_counts = (filtered.groupby("state", as_index=False).size()
                    .rename(columns={"size": "organisation_count"})
                    .sort_values("organisation_count", ascending=False))
    region_counts = (filtered.groupby("dgca_region", as_index=False).size()
                     .rename(columns={"size": "organisation_count"})
                     .sort_values("organisation_count", ascending=False))
    left, right = st.columns([1.5, 1], gap="medium")
    with left:
        fig = px.bar(state_counts.sort_values("organisation_count"),
                     x="organisation_count", y="state", orientation="h",
                     title="Recorded organisations by state",
                     labels={"organisation_count": "Organisations", "state": ""})
        render_chart(fig, height=max(340, 24 * len(state_counts) + 80))
    with right:
        render_table(region_counts, title="Organisations by DGCA region", max_height=340)

    section("Organisation directory")
    render_table(filtered[["organization_name", "city", "state", "dgca_region", "postal_code"]],
                 title="Directory", max_height=480)

    callout("warning",
            "State assignments include PIN-derived candidates and 11 unresolved records; they are not independently ""verified facility addresses. This analysis shows recorded register "
            "locations, not confirmed operating facilities, maintenance capacity, or geographic service coverage.")

# ─────────────────────────────  REGISTER CHANGES  ─────────────────────────────
elif page == "Register Changes":
    page_header("05 / REGULATORY REGISTER", "DGCA Register Intelligence",
                "Comparison of the historical 2024 and current 2026 CAR-145 registers.")

    data_dir = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed"
    comparison_file = data_dir / "mro_register_comparison_reviewed.csv"
    review_file = data_dir / "mro_register_name_variations_review.csv"

    if not comparison_file.exists():
        callout(
            "warning",
            "Reviewed comparison file not found. Run review_register_comparison.py from the project root "
            "to generate it before opening this page.",
            "Reviewed comparison file missing"
        )
    else:
        comparison = pd.read_csv(comparison_file).fillna("")
        if "status" not in comparison.columns:
            callout("error", "The reviewed comparison file does not contain a 'status' column.", "Invalid file")
            st.stop()

        status_counts = comparison["status"].value_counts()
        continuing = int(status_counts.get("Continuing", 0))
        probable = int(status_counts.get("Probable continuing - verify", 0))
        potentially_new = int(status_counts.get("Potentially new in 2026 - verify", 0))
        potentially_absent = int(status_counts.get("Potentially absent in 2026 - verify", 0))

        a, b, c, d = st.columns(4)
        a.metric("Exact continuing", f"{continuing:,}")
        b.metric("Probable matches · verify", f"{probable:,}")
        c.metric("Potentially new · verify", f"{potentially_new:,}")
        d.metric("Potentially absent · verify", f"{potentially_absent:,}")

        st.caption(
            f"{len(comparison):,} comparison records · 2024 source register: 149 entries · "
            "2026 source register: 161 entries."
        )

        section("Register comparison")
        chart = status_counts.rename_axis("Classification").reset_index(name="Records")
        fig = px.bar(
            chart, x="Classification", y="Records", color="Classification",
            title="2024–2026 register comparison",
            color_discrete_map={
                "Continuing": "#69b99b",
                "Probable continuing - verify": "#e5ad58",
                "Potentially new in 2026 - verify": "#6e9fc4",
                "Potentially absent in 2026 - verify": "#d17d79"
            }
        )
        fig.update_layout(showlegend=False)
        render_chart(fig, height=360)

        section("Register records")
        status_options = ["All"] + sorted(comparison["status"].dropna().unique().tolist())
        selected_status = st.selectbox("Filter records", status_options)
        display = comparison if selected_status == "All" else comparison[comparison["status"] == selected_status]
        render_table(display, title="Reviewed register comparison", max_height=480)

        section("Verification queue")
        if review_file.exists():
            review = pd.read_csv(review_file).fillna("")
            st.metric("Records requiring verification", f"{len(review):,}")
            render_table(review, title="Verification queue", max_height=480)
        else:
            callout(
                "info",
                "Verification-queue CSV was not found. The main reviewed comparison is still available.",
                "Queue file missing"
            )

        callout(
            "warning",
            "These are register-entry comparisons, not confirmed approvals, new market entrants, closures, "
            "or withdrawals. 'Probable continuing' records are name-variation candidates, not exact matches. "
            "All potential changes require manual verification against official DGCA records."
        )

# ─────────────────────────────  FLEET-MRO EVIDENCE ANALYSIS  ─────────────────────────────
elif page == "Fleet-MRO Evidence Analysis":
    page_header("06 / CAPABILITY DEPENDENCY", "Fleet-to-MRO Capability Dependency Intelligence",
                "Analyse scheduled aircraft fleet against verified Indian DGCA maintenance approvals.")

    fleet = load_data("""
        SELECT
            CASE
                WHEN UPPER(aircraft_model) LIKE '%A319%'
                  OR UPPER(aircraft_model) LIKE '%A320%'
                  OR UPPER(aircraft_model) LIKE '%A321%'
                    THEN 'Airbus A320 Family'
                WHEN UPPER(aircraft_model) LIKE '%737%'
                    THEN 'Boeing 737 Family'
                WHEN UPPER(aircraft_model) LIKE '%787%'
                    THEN 'Boeing 787 Family'
                WHEN UPPER(aircraft_model) LIKE '%777%'
                    THEN 'Boeing 777 Family'
                WHEN UPPER(aircraft_model) LIKE '%Q400%'
                  OR UPPER(aircraft_model) LIKE '%DASH 8%'
                    THEN 'Dash 8 Family'
                ELSE COALESCE(NULLIF(TRIM(manufacturer), ''), 'Other')
            END AS aircraft_family,
            COALESCE(NULLIF(TRIM(manufacturer), ''), 'Other') AS manufacturer,
            COUNT(*)::integer AS fleet_count
        FROM fleet_aircraft
        WHERE LOWER(TRIM(category)) = 'scheduled'
        GROUP BY 1, 2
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
            return "ATR"
        if "DASH 8" in value or "Q400" in value:
            return "Dash 8 Family"
        return None

    evidence["mapped_family"] = (
        evidence["aircraft_type"].apply(map_family) if not evidence.empty else pd.Series(dtype="object")
    )
    mapped = evidence[evidence["mapped_family"].notna()].copy()
    unmapped = evidence[evidence["mapped_family"].isna()].copy()

    provider_counts = (
        mapped.groupby("mapped_family")["organization_id"].nunique().to_dict() if not mapped.empty else {}
    )
    fleet["verified_provider_count"] = fleet["aircraft_family"].map(provider_counts).fillna(0).astype(int)
    fleet["aircraft_per_verified_provider"] = fleet.apply(
        lambda r: round(r["fleet_count"] / r["verified_provider_count"], 1)
        if r["verified_provider_count"] > 0 else None, axis=1)
    fleet["assessment"] = fleet["verified_provider_count"].apply(
        lambda n: "⚪ No verified evidence captured" if n == 0
        else "🟠 Limited documented providers - investigate" if n <= 2
        else "🟢 Multiple documented providers")

    a, b, c, d = st.columns(4)
    a.metric("Scheduled fleet", f"{int(fleet['fleet_count'].sum()):,}")
    b.metric("Aircraft groups", f"{len(fleet):,}")
    c.metric("Families with verified evidence", f"{int((fleet['verified_provider_count'] > 0).sum()):,}")
    d.metric("Verified DGCA providers", f"{int(mapped['organization_id'].nunique()) if not mapped.empty else 0:,}")

    section("Fleet-to-MRO dependency assessment")
    if evidence.empty:
        callout("warning",
                "No verified Indian DGCA aircraft-specific capability evidence has been captured. "
                "This does not mean that no MRO has the capability; provider coverage and dependency "
                "cannot yet be established.", "Evidence gap — not a capability absence")
    if not fleet.empty:
        fig = px.bar(fleet.sort_values("fleet_count"), x="fleet_count", y="aircraft_family",
                     color="verified_provider_count", orientation="h",
                     title="Scheduled fleet by family · shaded by verified providers",
                     color_continuous_scale=["#4a6178", "#e19a45", "#69b99b"],
                     labels={"fleet_count": "Aircraft", "aircraft_family": "",
                             "verified_provider_count": "Verified providers"})
        fig.update_layout(coloraxis_colorbar=dict(thickness=10, len=0.7,
                                                  tickfont=dict(color="#c5ced7", size=10),
                                                  title=dict(font=dict(color="#c5ced7", size=11))))
        render_chart(fig, height=max(320, 30 * len(fleet) + 100))
    render_table(fleet, title="Dependency assessment by aircraft family")
    st.caption("Aircraft per provider is a descriptive ratio, not maintenance capacity, "
               "available slots, workload or market share.")

    section("Verified Indian DGCA evidence")
    if evidence.empty:
        callout("info", "No verified domestic evidence records are currently available. "
                "Do not interpret missing evidence as absence of maintenance capability.", "No records captured")
    else:
        render_table(evidence, title="Verified evidence records", max_height=460)

    section("Unmapped aircraft evidence")
    if unmapped.empty:
        callout("success", "Every verified evidence record maps to a known aircraft family.", "All mapped")
    else:
        render_table(unmapped, title="Evidence not mapped to a fleet family")

    section("Evidence collection")
    template_path = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed" / "mro_capability_evidence_template.csv"
    if template_path.exists():
        with template_path.open("rb") as f:
            st.download_button("⬇  Download evidence collection template", data=f.read(),
                               file_name="mro_capability_evidence_template.csv", mime="text/csv")
    callout("info",
            "Only verified Indian DGCA evidence is counted in this domestic analysis. "
            "International approvals must be analysed separately.")

# ─────────────────────────────  DATA QUALITY  ─────────────────────────────
elif page == "Data Quality":
    page_header("07 / DATA GOVERNANCE", "Data Quality & Evidence Gaps",
                "Understand the completeness of the current organisation dataset.")

    row = quality.iloc[0]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total organisations", f"{int(row['total_organisations']):,}")
    c2.metric("Missing city", f"{int(row['missing_city']):,}")
    c3.metric("Missing state", f"{int(row['missing_state']):,}")
    c4.metric("Missing postal code", f"{int(row['missing_postal_code']):,}")

    q1, q2, q3 = st.columns(3)
    q1.metric("State assigned", f"{int(state_quality['state_assigned']):,}")
    q2.metric("State unresolved", f"{int(state_quality['state_unresolved']):,}")
    q3.metric("Capability evidence records", f"{capability_total:,}")

    section("Data completeness")
    quality_display = pd.DataFrame({
        "Field": ["City", "State", "Postal code", "DGCA region"],
        "Missing records": [int(row["missing_city"]), int(row["missing_state"]),
                            int(row["missing_postal_code"]), int(row["missing_region"])]
    })
    total_orgs = max(int(row["total_organisations"]), 1)
    quality_display["Missing %"] = (quality_display["Missing records"] / total_orgs * 100).round(1)

    left, right = st.columns([1.5, 1], gap="medium")
    with left:
        fig = px.bar(quality_display, x="Field", y="Missing records", title="Missing location information")
        render_chart(fig, height=360)
    with right:
        render_table(quality_display, title="Completeness detail", max_height=260)

    section("Capability evidence status")
    st.metric("Capability evidence records", f"{capability_total:,}")
    if capability_total == 0:
        callout("warning",
                "No organisation-specific capability evidence has been entered yet. "
                "Aircraft-specific coverage and maintenance capacity must not be inferred.", "Evidence gap")

    section("Approval verification")
    render_table(approvals, title="Approval verification summary")
    render_table(approval_verification, title="Approval verification status")
    callout("warning",
            "All 149 historical approval records are currently marked Pending manual verification. "
            "A register listing is not equivalent to independently verified current approval scope.")

    callout("info",
            "Data-quality counts describe missing values in the current database. "
            "They do not establish the correctness of every populated field.")

st.divider()
st.caption("AEROSUPPLY INDIA | Aviation Fleet Intelligence")