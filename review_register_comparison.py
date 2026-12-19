import pandas as pd
from pathlib import Path

folder = Path("AEROSUPPLY-INDIA/data/processed")
source = folder / "mro_register_comparison_2024_2026.csv"

df = pd.read_csv(source, dtype=str).fillna("")

# Explicit candidate pairs identified during manual review.
approved_candidates = [
    ("M/s TRANS BHARAT AVIATION (P) LTD",
     "TRANS BHARAT AVIATION (P) LTD"),
    ("M/s lnterGlobe Aviation Ltd.(lndiGo)",
     "INTERGLOBE AVIATION LTD. (INDIGO)")
]

def norm(value):
    import re
    value = str(value).upper()
    value = re.sub(r"[^A-Z0-9]", "", value)
    return value

changed = []

for old_name, new_name in approved_candidates:
    old_norm, new_norm = norm(old_name), norm(new_name)

    old_rows = df.index[
        df["status"].str.startswith("Potentially absent", na=False)
        & df["2024_name"].apply(norm).eq(old_norm)
    ].tolist()

    new_rows = df.index[
        df["status"].str.startswith("Potentially new", na=False)
        & df["2026_name"].apply(norm).eq(new_norm)
    ].tolist()

    if len(old_rows) == 1 and len(new_rows) == 1:
        i, j = old_rows[0], new_rows[0]

        combined = {
            "status": "Probable continuing - verify",
            "match_method": "Manual name-variation candidate",
            "2024_serial": df.at[i, "2024_serial"],
            "2024_name": df.at[i, "2024_name"],
            "2026_serial": df.at[j, "2026_serial"],
            "2026_name": df.at[j, "2026_name"]
        }

        df.loc[i] = combined
        df = df.drop(index=j).reset_index(drop=True)
        changed.append((old_name, new_name))
    else:
        print("Not changed; expected one unique row on each side:", old_name)

output = folder / "mro_register_comparison_reviewed.csv"
review = folder / "mro_register_name_variations_review.csv"

df.to_csv(output, index=False, encoding="utf-8-sig")

df[df["status"].str.contains("verify", case=False, na=False)].to_csv(
    review, index=False, encoding="utf-8-sig"
)

print("\nUpdated pairs:", len(changed))
print("\nComparison summary:")
print(df["status"].value_counts().to_string())
print("\nSaved:", output)
print("Saved:", review)
