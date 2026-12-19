from pathlib import Path
import re
import shutil

app_path = Path("app.py")
backup = Path("app_before_redesign.py")

shutil.copy2(app_path, backup)
app = app_path.read_text(encoding="utf-8-sig")

new_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #14283f;
    --navy-deep: #0d1d30;
    --orange: #e87532;
    --paper: #f4f6f8;
    --white: #ffffff;
    --ink: #1b2c3d;
    --muted: #728094;
    --line: #e2e7ed;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1500px;
    padding: 2rem 3rem 3rem 3rem;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--navy) !important;
    letter-spacing: -0.035em;
}

h1 {font-size: 2.25rem !important; font-weight: 800 !important;}
h2 {font-size: 1.45rem !important; font-weight: 750 !important;}
h3 {font-size: 1.08rem !important; font-weight: 700 !important;}

p, label, span, li {
    color: var(--ink);
}

[data-testid="stSidebar"] {
    background: var(--navy-deep);
    border-right: 1px solid #263c54;
}

[data-testid="stSidebar"] * {
    color: #e8eef5 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #aebdce !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    border-radius: 8px;
    padding: 9px 12px;
    margin: 3px 0;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #20364d;
}

[data-testid="stMetric"] {
    background: var(--white);
    border: 1px solid var(--line);
    border-top: 3px solid var(--orange);
    border-radius: 10px;
    padding: 20px 20px 16px 20px;
    box-shadow: 0 3px 12px rgba(20,40,63,0.035);
}

[data-testid="stMetricLabel"] p {
    color: var(--muted) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: var(--navy) !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    font-size: 0.75rem;
}

[data-testid="stDataFrame"], [data-testid="stTable"] {
    background: var(--white);
    border: 1px solid var(--line);
    border-radius: 10px;
}

.stButton > button, .stDownloadButton > button {
    background: var(--navy);
    color: white;
    border: 1px solid var(--navy);
    border-radius: 7px;
    font-weight: 600;
    padding: 0.55rem 1rem;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    background: var(--orange);
    border-color: var(--orange);
    color: white;
}

[data-testid="stSelectbox"] > div,
[data-testid="stFileUploader"] {
    border-radius: 8px;
}

hr {
    border-color: var(--line);
}

[data-testid="stAlert"] {
    border-radius: 9px;
}

.aero-masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: var(--navy);
    color: white;
    padding: 22px 26px;
    border-radius: 12px;
    margin-bottom: 24px;
    border-left: 5px solid var(--orange);
}

.aero-brand {
    font-family: 'Manrope', sans-serif;
    font-size: 1.35rem;
    font-weight: 800;
    letter-spacing: 0.07em;
    color: white;
}

.aero-subtitle {
    color: #bdcbd9;
    font-size: 0.78rem;
    margin-top: 5px;
    letter-spacing: 0.04em;
}

.aero-status {
    color: #f4a36f;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

.aero-section-label {
    color: var(--orange);
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    margin-bottom: 7px;
}

@media (max-width: 800px) {
    .block-container {padding: 1rem;}
    .aero-masthead {padding: 16px; flex-direction: column; align-items: flex-start; gap: 12px;}
}
</style>
"""

pattern = r'st\.markdown\("""\s*<style>.*?</style>\s*""",\s*unsafe_allow_html=True\s*\)'
app, count = re.subn(pattern,
    'st.markdown("""' + new_css + '""", unsafe_allow_html=True)',
    app, count=1, flags=re.S)

if count == 0:
    raise RuntimeError("Existing CSS block not found. Original app was not changed.")

old_header = '''st.title("✈️ AEROSUPPLY INDIA")
st.caption("Aviation Fleet Intelligence & Maintenance Ecosystem Analytics")
st.divider()'''

new_header = '''st.markdown("""
<div class="aero-masthead">
  <div>
    <div class="aero-brand">AEROSUPPLY INDIA</div>
    <div class="aero-subtitle">FLEET INTELLIGENCE &nbsp; / &nbsp; MRO ECOSYSTEM ANALYTICS</div>
  </div>
  <div class="aero-status">AVIATION INTELLIGENCE PLATFORM</div>
</div>
""", unsafe_allow_html=True)'''

if old_header in app:
    app = app.replace(old_header, new_header, 1)
else:
    print("Note: Header pattern differed; CSS theme was still applied.")

compile(app, str(app_path), "exec")
app_path.write_text(app, encoding="utf-8")

print("AEROSUPPLY design system applied.")
print("Backup saved as:", backup)
print("Python syntax check passed.")
