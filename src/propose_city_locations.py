
import re
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent / "AEROSUPPLY-INDIA"
)

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "mro_locations_review.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "mro_city_review.csv"
)


# --------------------------------------------------
# 2. CITY ALIASES
# --------------------------------------------------

CITY_ALIASES = {
    "Delhi": [
        "NEW DELHI", "DELHI", "IGI AIRPORT",
        "ROHINI HELIPORT", "SAFDARJUNG", "PALAM", "DWARKA"
    ],
    "Gurugram": [
        "GURGAON", "GURUGRAM", "UDYOG VIHAR",
        "SOHNA", "RAISINA"
    ],
    "Bhiwani": ["BHIWANI"],
    "Jaipur": ["JAIPUR"],
    "Ajmer": ["AJMER"],
    "Noida": ["NOIDA"],
    "Greater Noida": ["GREATER NOIDA"],
    "Aligarh": ["ALIGARH"],
    "Kanpur": ["KANPUR"],
    "Lucknow": ["LUCKNOW"],
    "Dehradun": ["DEHRADUN"],
    "Mumbai": [
        "MUMBAI", "JUHU", "VILE PARLE", "ANDHERI",
        "SANTACRUZ", "BANDRA", "KALINA"
    ],
    "Pune": ["PUNE", "SASWAD", "LONAVLA"],
    "Nagpur": ["NAGPUR"],
    "Palghar": ["PALGHAR"],
    "Nashik": ["NASHIK"],
    "Jalgaon": ["JALGAON"],
    "Gondia": ["GONDIA"],
    "Raipur": ["RAIPUR"],
    "Ahmedabad": ["AHMEDABAD"],
    "Vadodara": ["VADODARA", "BARODA"],
    "Bhavnagar": ["BHAVNAGAR"],
    "Amreli": ["AMRELI"],
    "Bhopal": ["BHOPAL"],
    "Seoni": ["SEONI"],
    "Khajuraho": ["KHAJURAHO"],
    "Chhindwara": ["CHHINDWARA"],
    "Ratlam": ["RATLAM"],
    "Guna": ["GUNA"],
    "Sagar": ["SAGAR"],
    "Bengaluru": [
        "BENGALURU", "BANGALORE", "WHITEFIELD",
        "DEVANAHALLI", "YELAHANKA", "JAKKUR"
    ],
    "Hosur": ["HOSUR", "BELAGONDAPALLI"],
    "Chalakudy": ["CHALAKUDY"],
    "Hyderabad": [
        "HYDERABAD", "SHAMSHABAD", "BEGUMPET",
        "DUNDIGAL", "MADHAPUR"
    ],
    "Chennai": [
        "CHENNAI", "TAMBARAM", "PALLAVARAM",
        "MEENAMBAKKAM", "CHROMPET"
    ],
    "Salem": ["SALEM"],
    "Coimbatore": ["COIMBATORE"],
    "Kolkata": [
        "KOLKATA", "BALLYGUNGE", "HAZRA ROAD"
    ],
    "Durgapur": ["DURGAPUR"],
    "Jamshedpur": ["JAMSHEDPUR"],
    "Ranchi": ["RANCHI"],
    "Guwahati": ["GUWAHATI"],
    "Bhubaneswar": [
        "BHUBANESWAR", "KHANDAGIRI", "KOLATHIA"
    ],
    "Patna": ["PATNA"],
    "Ayodhya": ["AYODHYA"],
}


# --------------------------------------------------
# 3. AUTOMATIC CITY MATCHING
# --------------------------------------------------

def find_city_candidate(address):

    if pd.isna(address):
        return None, "No address available"

    address_upper = str(address).upper()

    matched_cities = []

    for city, aliases in CITY_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<![A-Z])"
                + re.escape(alias)
                + r"(?![A-Z])"
            )

            if re.search(pattern, address_upper):
                matched_cities.append(city)
                break

    matched_cities = list(dict.fromkeys(matched_cities))

    if len(matched_cities) == 1:
        return matched_cities[0], "Candidate - manual review"

    if len(matched_cities) > 1:
        return None, "Multiple city matches - manual review"

    return None, "No city candidate found"


# --------------------------------------------------
# 4. REVIEWED ADDRESS CORRECTIONS
# --------------------------------------------------

# These are proposed interpretations of the supplied
# address text. They are not independently verified.

REVIEWED_LOCATIONS = {

    # ID 20: Insufficient location evidence
    20: {
        "city": None,
        "locality": None,
        "district": None,
        "status": "Unresolved - verification required"
    },

    # Narnaul Airstrip / Bachhod addresses.
    # Narnaul is not automatically treated as the city.
    31: {
        "city": None,
        "locality": "Bachhod",
        "district": "Mahendragarh",
        "status": "Locality and district identified - city review required"
    },
    35: {
        "city": None,
        "locality": "Bachhod",
        "district": "Mahendragarh",
        "status": "Locality and district identified - city review required"
    },
    38: {
        "city": None,
        "locality": "Bachhod",
        "district": "Mahendragarh",
        "status": "Locality and district identified - city review required"
    },

    # Barhi industrial area, Sonipat
    37: {
        "city": "Sonipat",
        "locality": "Barhi",
        "district": "Sonipat",
        "status": "Manual candidate - verify"
    },

    # Sahibabad Industrial Area, Ghaziabad
    55: {
        "city": "Ghaziabad",
        "locality": "Sahibabad Industrial Area",
        "district": "Ghaziabad",
        "status": "Manual candidate - verify"
    },

    # NSEZ, Noida Phase II
    56: {
        "city": "Noida",
        "locality": "NSEZ, Phase II",
        "district": "Gautam Buddha Nagar",
        "status": "Manual candidate - verify"
    },

    # Mandsaur Airfield
    59: {
        "city": "Mandsaur",
        "locality": "Mandsaur Airfield",
        "district": "Mandsaur",
        "status": "Manual candidate - verify"
    },

     
    97: {
       "city": "Bhopal",
       "locality": "Paravalia",
       "district": "Bhopal",
       "status": "Manual correction - review required"
    },
    
    # Mopa airport location
    107: {
        "city": None,
        "locality": "Mopa",
        "district": "North Goa",
        "status": "Airport locality identified - city review required"
    },

    # Assolda / Curchorem
    108: {
        "city": "Curchorem",
        "locality": "Assolda",
        "district": "South Goa",
        "status": "Manual candidate - verify"
    },

    # ID 110: Boovanahalli, city unresolved
    110: {
        "city": None,
        "locality": "Boovanahalli",
        "district": None,
        "status": "Unresolved - verification required"
    },

    # Tambaram Sanatorium
    127: {
        "city": "Tambaram",
        "locality": "Tambaram Sanatorium",
        "district": "Kanchipuram",
        "status": "Manual candidate - verify"
    },

    # Kolkata address
    138: {
        "city": "Kolkata",
        "locality": "Manujendra Dutta Road",
        "district": "North 24 Parganas",
        "status": "Manual candidate - verify"
    },

    # Bhubaneswar airport
    145: {
        "city": "Bhubaneswar",
        "locality": "Biju Patnaik International Airport",
        "district": "Khordha",
        "status": "Manual candidate - verify"
    },

    # BPI Airport
    146: {
        "city": "Bhubaneswar",
        "locality": "BPI Airport",
        "district": "Khordha",
        "status": "Manual candidate - verify"
    },

    # Greater Noida, not Gurugram
    54: {
        "city": "Greater Noida",
        "locality": "Udyog Vihar",
        "district": "Gautam Buddha Nagar",
        "status": "Manual correction - review required"
    },
}


# --------------------------------------------------
# 5. LOAD AND VALIDATE INPUT
# --------------------------------------------------

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Input file not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

required_columns = [
    "organization_id",
    "organization_name",
    "address"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

if df["organization_id"].duplicated().any():
    raise ValueError(
        "Duplicate organization IDs found in input."
    )

print("Input loaded successfully.")
print("Total records:", len(df))


# --------------------------------------------------
# 6. GENERATE AUTOMATIC CITY CANDIDATES
# --------------------------------------------------

results = df["address"].apply(find_city_candidate)

df["city_candidate"] = results.apply(
    lambda result: result[0]
)

df["city_review_status"] = results.apply(
    lambda result: result[1]
)

# Initialise separate location fields
df["locality_candidate"] = None
df["district_candidate"] = None


# --------------------------------------------------
# 7. APPLY REVIEWED LOCATION CORRECTIONS
# --------------------------------------------------

for org_id, location in REVIEWED_LOCATIONS.items():

    mask = df["organization_id"] == org_id

    if not mask.any():
        print(
            f"Warning: Organization ID {org_id} not found."
        )
        continue

    df.loc[mask, "city_candidate"] = location["city"]

    df.loc[mask, "locality_candidate"] = (
        location["locality"]
    )

    df.loc[mask, "district_candidate"] = (
        location["district"]
    )

    df.loc[mask, "city_review_status"] = (
        location["status"]
    )


# --------------------------------------------------
# 8. PRESERVE EVIDENCE
# --------------------------------------------------

df["city_evidence"] = df["address"]

df["location_verification_status"] = "Pending verification"


# --------------------------------------------------
# 9. SAVE OUTPUT
# --------------------------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(OUTPUT_FILE, index=False)


# --------------------------------------------------
# 10. VALIDATION REPORT
# --------------------------------------------------

print("\n========== LOCATION REVIEW REPORT ==========")

print("\nTotal records:", len(df))

print("\nReview status:")
print(
    df["city_review_status"].value_counts(
        dropna=False
    )
)

print("\nCity candidates:")
print(
    df["city_candidate"].value_counts(
        dropna=False
    )
)

print("\nReviewed location records:")
print(
    df[
        df["organization_id"].isin(
            REVIEWED_LOCATIONS.keys()
        )
    ][
        [
            "organization_id",
            "organization_name",
            "city_candidate",
            "locality_candidate",
            "district_candidate",
            "city_review_status"
        ]
    ].to_string(index=False)
)

print("\nOutput saved to:")
print(OUTPUT_FILE)

print("\nLocation review preparation completed.")
