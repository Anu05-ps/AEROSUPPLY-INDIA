from pathlib import Path
import csv
import re
from collections import defaultdict
from difflib import SequenceMatcher

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed"

OLD_FILE = DATA / "dgca_car145_organisations_cleaned.csv"
NEW_FILE = DATA / "dgca_car145_2026_tables_raw.csv"

def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def clean(value):
    value = (value or "").upper().strip()
    value = re.sub(r"[^A-Z0-9 ]", " ", value)
    return re.sub(r"\s+", " ", value).strip()

def canonical(value):
    value = clean(value)
    suffixes = {
        "PRIVATE LIMITED", "PVT LIMITED", "PVT LTD",
        "PRIVATE LTD", "LIMITED", "LTD", "LLP", "PVT"
    }
    words = value.split()
    while words and " ".join(words[-2:]) in suffixes:
        words = words[:-2]
    if words and words[-1] in suffixes:
        words = words[:-1]
    return " ".join(words)

old = read_csv(OLD_FILE)
new = read_csv(NEW_FILE)

old_remaining = set(range(len(old)))
new_remaining = set(range(len(new)))
matches = []
reviews = []

def match_groups(key_function, match_type):
    old_groups = defaultdict(list)
    new_groups = defaultdict(list)

    for i in old_remaining:
        old_groups[key_function(old[i].get("organization_name", ""))].append(i)

    for i in new_remaining:
        new_groups[key_function(new[i].get("Name of Organization", ""))].append(i)

    for key in old_groups.keys() & new_groups.keys():
        if not key:
            continue
        oi, ni = old_groups[key], new_groups[key]

        if len(oi) == 1 and len(ni) == 1:
            o, n = oi[0], ni[0]
            matches.append((o, n, match_type))
            old_remaining.remove(o)
            new_remaining.remove(n)
        else:
            reviews.append({
                "match_type": "Ambiguous duplicate group",
                "2024_records": " | ".join(old[x].get("organization_name", "") for x in oi),
                "2026_records": " | ".join(new[x].get("Name of Organization", "") for x in ni),
                "similarity": ""
            })

match_groups(clean, "Exact normalized name")
match_groups(canonical, "Legal suffix normalized")

# Find possible spelling/name variations for manual review.
for oi in sorted(old_remaining):
    old_name = old[oi].get("organization_name", "")
    old_key = canonical(old_name)
    candidates = []

    for ni in sorted(new_remaining):
        new_name = new[ni].get("Name of Organization", "")
        score = SequenceMatcher(None, old_key, canonical(new_name)).ratio()
        if score >= 0.78:
            candidates.append((score, ni))

    for score, ni in sorted(candidates, reverse=True)[:3]:
        reviews.append({
            "match_type": "Possible name variation - verify manually",
            "2024_records": old_name,
            "2026_records": new[ni].get("Name of Organization", ""),
            "similarity": round(score, 3)
        })

def write_csv(filename, rows, fields):
    with (DATA / filename).open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

comparison = []

for oi, ni, method in matches:
    comparison.append({
        "status": "Continuing",
        "match_method": method,
        "2024_serial": old[oi].get("source_serial_number", ""),
        "2024_name": old[oi].get("organization_name", ""),
        "2026_serial": new[ni].get("Sr.No", ""),
        "2026_name": new[ni].get("Name of Organization", "")
    })

new_records = [{
    "status": "Potentially new in 2026 - verify",
    "match_method": "No safe automatic match",
    "2024_serial": "",
    "2024_name": "",
    "2026_serial": new[i].get("Sr.No", ""),
    "2026_name": new[i].get("Name of Organization", "")
} for i in sorted(new_remaining)]

removed_records = [{
    "status": "Potentially absent in 2026 - verify",
    "match_method": "No safe automatic match",
    "2024_serial": old[i].get("source_serial_number", ""),
    "2024_name": old[i].get("organization_name", ""),
    "2026_serial": "",
    "2026_name": ""
} for i in sorted(old_remaining)]

comparison.extend(new_records)
comparison.extend(removed_records)

fields = ["status", "match_method", "2024_serial", "2024_name", "2026_serial", "2026_name"]

write_csv("mro_register_comparison_2024_2026.csv", comparison, fields)
write_csv("potential_new_2026.csv", new_records, fields)
write_csv("potential_removed_2024.csv", removed_records, fields)
write_csv(
    "name_match_manual_review.csv",
    reviews,
    ["match_type", "2024_records", "2026_records", "similarity"]
)

print("\n========== COMPARISON SUMMARY ==========")
print(f"2024 records: {len(old)}")
print(f"2026 records: {len(new)}")
print(f"Continuing matches: {len(matches)}")
print(f"Potentially new in 2026: {len(new_records)}")
print(f"Potentially absent from 2026: {len(removed_records)}")
print(f"Manual review candidates: {len(reviews)}")
print("\nFiles saved in:", DATA)
print("1. mro_register_comparison_2024_2026.csv")
print("2. potential_new_2026.csv")
print("3. potential_removed_2024.csv")
print("4. name_match_manual_review.csv")
