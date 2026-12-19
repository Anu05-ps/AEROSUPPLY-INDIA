from pathlib import Path
import json
import re
import time
import urllib.request
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent / "AEROSUPPLY-INDIA"
INPUT = ROOT / "data" / "processed" / "mro_location_master_review.csv"
OUTPUT = ROOT / "data" / "processed" / "mro_pincode_validation.csv"
CACHE = ROOT / "data" / "processed" / "pincode_api_cache.json"

def clean(value):
    if pd.isna(value):
        return ""
    return re.sub(r"[^a-z0-9]", "", str(value).lower())

def get_pin(value):
    if pd.isna(value):
        return ""
    digits = re.sub(r"\D", "", str(value).split(".")[0])
    return digits if len(digits) == 6 else ""

def lookup(pin):
    url = f"https://api.postalpincode.in/pincode/{pin}"
    request = urllib.request.Request(
        url, headers={"User-Agent": "AeroSupplyIndia/1.0"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not data or data[0].get("Status") != "Success":
        return {"status": "No records"}

    offices = data[0].get("PostOffice") or []
    return {
        "status": "Success" if offices else "No records",
        "states": " | ".join(sorted({
            x["State"].strip() for x in offices if x.get("State")
        })),
        "districts": " | ".join(sorted({
            x["District"].strip() for x in offices if x.get("District")
        }))
    }

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Master CSV not found: {INPUT}")

    df = pd.read_csv(INPUT, dtype=str)
    if "pincode" not in df.columns:
        raise ValueError("Column 'pincode' not found in master CSV.")

    df["pincode_clean"] = df["pincode"].apply(get_pin)

    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    pins = sorted(set(df["pincode_clean"]) - {""})

    for i, pin in enumerate(pins, 1):
        if pin not in cache:
            try:
                cache[pin] = lookup(pin)
                print(f"{i}/{len(pins)} Checked {pin}: {cache[pin]['status']}")
            except Exception as error:
                cache[pin] = {"status": "Error", "error": str(error)}
                print(f"{pin}: {error}")

            CACHE.parent.mkdir(parents=True, exist_ok=True)
            CACHE.write_text(json.dumps(cache, indent=2))
            time.sleep(0.2)

    df["api_status"] = df["pincode_clean"].map(
        lambda p: cache.get(p, {}).get("status", "") if p else ""
    )
    df["api_states"] = df["pincode_clean"].map(
        lambda p: cache.get(p, {}).get("states", "") if p else ""
    )
    df["api_districts"] = df["pincode_clean"].map(
        lambda p: cache.get(p, {}).get("districts", "") if p else ""
    )

    def compare(row):
        if not row["pincode_clean"]:
            return "Missing or invalid PIN"
        if row["api_status"] != "Success":
            return "Lookup failed - review"

        state = clean(row.get("state_candidate", ""))
        if not state:
            state = clean(row.get("union_territory_candidate", ""))
        district = clean(row.get("district_candidate", ""))

        states = [clean(x) for x in row["api_states"].split("|")]
        districts = [clean(x) for x in row["api_districts"].split("|")]

        if state and not any(state in x or x in state for x in states):
            return "STATE CONFLICT - investigate"
        if district and not any(district in x or x in district for x in districts):
            return "DISTRICT CONFLICT - investigate"
        return "PIN match - manual review required"

    df["pincode_validation_result"] = df.apply(compare, axis=1)
    df["pincode_validation_source"] = "India Post lookup API"
    df["location_verification_status"] = "Pending verification"

    df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

    print("\nVALIDATION COMPLETE")
    print("Total organisations:", len(df))
    print("Unique PIN codes checked:", len(pins))
    print("Output:", OUTPUT)
    print(df["pincode_validation_result"].value_counts().to_string())

if __name__ == "__main__":
    main()
