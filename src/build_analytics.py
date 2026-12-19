from sqlalchemy import text
from db_connection import engine

views = {
"v_fleet_overview": """
CREATE OR REPLACE VIEW v_fleet_overview AS
SELECT category, COUNT(*) AS aircraft_count,
       COUNT(DISTINCT operator_name) AS operator_count,
       COUNT(DISTINCT manufacturer) AS manufacturer_count
FROM fleet_aircraft
GROUP BY category
""",

"v_fleet_manufacturer": """
CREATE OR REPLACE VIEW v_fleet_manufacturer AS
SELECT category, manufacturer, COUNT(*) AS aircraft_count
FROM fleet_aircraft
GROUP BY category, manufacturer
""",

"v_fleet_aircraft_family": """
CREATE OR REPLACE VIEW v_fleet_aircraft_family AS
SELECT category, manufacturer,
CASE
 WHEN aircraft_type ILIKE '%A320%' OR aircraft_type ILIKE '%A321%'
      OR aircraft_type ILIKE '%A319%' THEN 'Airbus A320 Family'
 WHEN aircraft_type ILIKE '%737%' THEN 'Boeing 737 Family'
 WHEN aircraft_type ILIKE '%787%' THEN 'Boeing 787 Family'
 WHEN aircraft_type ILIKE '%777%' THEN 'Boeing 777 Family'
 WHEN aircraft_type ILIKE '%ATR 72%' THEN 'ATR 72 Family'
 WHEN aircraft_type ILIKE '%Dash 8%' THEN 'Dash 8 Family'
 ELSE COALESCE(NULLIF(aircraft_type, ''), 'Unclassified')
END AS aircraft_family,
COUNT(*) AS aircraft_count
FROM fleet_aircraft
GROUP BY category, manufacturer, aircraft_family
""",

"v_fleet_aircraft_type": """
CREATE OR REPLACE VIEW v_fleet_aircraft_type AS
SELECT category, manufacturer, aircraft_type,
       aircraft_model, COUNT(*) AS aircraft_count
FROM fleet_aircraft
GROUP BY category, manufacturer, aircraft_type, aircraft_model
""",

"v_mro_region_distribution": """
CREATE OR REPLACE VIEW v_mro_region_distribution AS
SELECT COALESCE(NULLIF(TRIM(dgca_region), ''), 'Unspecified') AS region,
       COUNT(*) AS organisation_count
FROM mro_organizations
GROUP BY region
""",

"v_mro_state_distribution": """
CREATE OR REPLACE VIEW v_mro_state_distribution AS
SELECT COALESCE(NULLIF(TRIM(state), ''), 'Unverified') AS state,
       COUNT(*) AS organisation_count
FROM mro_organizations
GROUP BY state
""",

"v_mro_approval_summary": """
CREATE OR REPLACE VIEW v_mro_approval_summary AS
SELECT approval_type, approval_status, verification_status,
       COUNT(*) AS approval_count
FROM approval_records
GROUP BY approval_type, approval_status, verification_status
""",

"v_mro_data_quality": """
CREATE OR REPLACE VIEW v_mro_data_quality AS
SELECT COUNT(*) AS total_organisations,
       COUNT(*) FILTER (WHERE city IS NULL OR TRIM(city) = '') AS missing_city,
       COUNT(*) FILTER (WHERE state IS NULL OR TRIM(state) = '') AS missing_state,
       COUNT(*) FILTER (WHERE postal_code IS NULL OR TRIM(postal_code) = '') AS missing_postal_code,
       COUNT(*) FILTER (WHERE dgca_region IS NULL OR TRIM(dgca_region) = '') AS missing_region
FROM mro_organizations
"""
}

with engine.begin() as connection:
    for name, query in views.items():
        connection.execute(text(query))
        print(f"Created: {name}")

print("\nAnalytics views created successfully.")
