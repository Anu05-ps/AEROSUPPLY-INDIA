# ✈️ AEROSUPPLY INDIA
## Aviation Fleet Intelligence & Maintenance Analytics

### Fleet-to-MRO Capability Dependency Intelligence for India's Aviation Ecosystem

**A research-driven aviation analytics and data engineering platform examining the relationship between India's commercial aircraft fleet composition, DGCA-listed Maintenance, Repair and Overhaul (MRO) organisations, geographic distribution and documented maintenance capability evidence.**

![Python](https://img.shields.io/badge/Python-Data%20Engineering-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791)
![Streamlit](https://img.shields.io/badge/Streamlit-Analytics%20Dashboard-FF4B4B)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458)
![Status](https://img.shields.io/badge/Project-Research%20Prototype-orange)

---

# 1. Project Overview

India's aviation industry is experiencing substantial fleet expansion and increasing operational complexity. As the commercial aircraft fleet grows, the maintenance ecosystem must support a diverse range of aircraft families, manufacturers, operators and technical requirements.

Maintenance, Repair and Overhaul (MRO) services are essential to aircraft airworthiness, operational reliability and long-term fleet sustainability.

However, analysing the aviation ecosystem requires more than counting aircraft or listing approved maintenance organisations.

A key question is whether the available MRO ecosystem has documented maintenance capabilities relevant to the composition of the aircraft fleet.

**AEROSUPPLY INDIA** is an aviation intelligence platform designed to investigate this relationship through structured data engineering, regulatory data analysis, geographic intelligence and evidence-based capability assessment.

The platform combines:

- Aircraft registration and fleet composition data.
- DGCA CAR-145 maintenance organisation listings.
- Historical and current regulatory register comparison.
- Geographic classification of MRO organisations.
- Aircraft manufacturer and family analysis.
- Fleet age and operator concentration analysis.
- Organisation-specific maintenance capability evidence.

The project's central analytical concept is:

> **Fleet-to-MRO Capability Dependency Intelligence**

Rather than assuming that an approved MRO organisation can maintain every aircraft type, the platform establishes a framework for comparing fleet requirements with documented, organisation-specific approval evidence.

---

# 2. Problem Statement

India's commercial aviation fleet consists of multiple aircraft manufacturers, aircraft families and operational categories.

At the same time, the country's MRO ecosystem contains organisations distributed across different regions and locations.

Three important analytical challenges arise:

1. Fleet composition and MRO organisation distribution are generally represented in separate datasets.
2. Public organisation listings do not necessarily provide detailed aircraft-specific maintenance approval scopes.
3. Geographic presence does not establish that an organisation has the technical approval or operational capacity to maintain a particular aircraft family.

Consequently, counting aircraft and approved MRO organisations independently does not establish whether the maintenance ecosystem is aligned with the fleet.

AEROSUPPLY INDIA addresses this information gap by building a structured aviation intelligence framework that brings these datasets together while preserving the distinction between verified facts, inferred classifications and missing evidence.

---

# 3. Research Question

### Primary Research Question

**Does India's MRO capability distribution align with the maintenance needs and growth of its commercial aircraft fleet?**

### Supporting Research Questions

| ID | Research question |
|---|---|
| RQ01 | What is the composition of India's commercial aircraft fleet? |
| RQ02 | Which aircraft families and manufacturers dominate the scheduled fleet? |
| RQ03 | How concentrated is the scheduled fleet among airline operators? |
| RQ04 | What is the manufacturing-year profile of the scheduled fleet? |
| RQ05 | How are DGCA-listed CAR-145 organisations distributed geographically? |
| RQ06 | How has the DGCA CAR-145 organisation register changed between 2024 and 2026? |
| RQ07 | What organisation-specific maintenance capability evidence is available? |
| RQ08 | What additional evidence is required to evaluate fleet-to-MRO capability dependency? |

---

# 4. Project Objectives

The project has six primary objectives.

### 4.1 Fleet Intelligence

- Build a structured aircraft fleet dataset.
- Classify aircraft into manufacturer and aircraft-family groups.
- Separate scheduled and non-scheduled aircraft.
- Analyse airline operator distribution.
- Examine fleet manufacturing-year distribution.

### 4.2 MRO Ecosystem Intelligence

- Extract DGCA CAR-145 organisation records.
- Standardise organisation names and addresses.
- Analyse regional and state-level distribution.
- Maintain historical approval-register information.

### 4.3 Geographic Intelligence

- Identify geographic distribution patterns.
- Validate available PIN-code information.
- Classify state assignments using available location evidence.
- Identify unresolved geographic records.

### 4.4 Regulatory Register Comparison

- Compare the 2024 and 2026 DGCA organisation registers.
- Identify continuing entries.
- Identify potential new and potentially absent entries.
- Maintain uncertain name matches for manual verification.

### 4.5 Capability Evidence Intelligence

- Create a structured framework for collecting organisation-specific maintenance capability evidence.
- Record aircraft types, engines, components and maintenance scope.
- Distinguish verified evidence from pending verification.
- Prepare the foundation for aircraft-family-to-MRO matching.

### 4.6 Analytics and Visualisation

- Integrate analytical outputs into PostgreSQL.
- Develop SQL-based analytical views.
- Build an interactive Streamlit dashboard.
- Present research findings and data-quality limitations.

---

# 5. Dataset Overview and Sources

The platform uses multiple datasets with different reporting dates and purposes.

| Dataset | Source | Purpose |
|---|---|---|
| Aircraft registration dataset | vtaircrafts project | Aircraft fleet analysis |
| Historical CAR-145 register | Lok Sabha / DGCA | Historical MRO organisation analysis |
| Current CAR-145 register | DGCA | Current register comparison |
| MRO geographic records | Derived from organisation addresses and PIN codes | Geographic classification |
| Capability evidence template | Project evidence framework | Organisation-specific capability collection |
| Annual aviation statistics | Ministry of Civil Aviation | Historical industry context |

## 5.1 Aircraft Fleet Dataset

**Source:** [vtaircrafts GitHub repository](https://github.com/Nik-code/vtaircrafts)

The aircraft registration dataset contains aircraft-level information, including:

- Registration number.
- Aircraft model.
- ICAO aircraft type.
- Manufacturer.
- Aircraft operator.
- Aircraft category.
- Number of seats.
- Manufacturing year.
- Owner and lessor information where available.

**Dataset snapshot:** 31 October 2026.

Validated dataset size:

- Total records: 1,302.
- Scheduled aircraft: 831.
- Non-scheduled aircraft: 471.
- Unique registrations: 1,302.

## 5.2 Historical DGCA CAR-145 Register

**Source:** Lok Sabha Unstarred Question No. 634, answered on 6 February 2025.

[View official Lok Sabha document](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/184/AU634_e735hh.pdf?source=lsapps)

The annexure contains the DGCA-approved CAR-145 aircraft maintenance organisation listing as of 10 August 2024.

Validated records:

- Total organisations: 149.
- Serial numbers: 1–149.
- Duplicate serial numbers: 0.
- Basic data-quality checks passed: 138.
- Records with missing PIN codes: 11.

These records form the historical reference dataset for the MRO ecosystem analysis.

## 5.3 Current DGCA CAR-145 Register

**Source:** Directorate General of Civil Aviation.

[View current DGCA domestic CAR-145 organisation register](https://public-prd-dgca.s3.ap-south-1.amazonaws.com/InventoryList/aircraft/maintenanceOrgs/Domestic/A%28i%29-Domestic%20CAR%20145%20Org.pdf)

Register reporting date: 2 October 2026.

The extracted register contains 161 listed organisation entries.

The comparison retains potentially duplicate or differently named entries for review rather than assuming every name variation represents a new organisation.

## 5.4 Ministry of Civil Aviation Annual Report

[Annual Report 2024–25](https://www.civilaviation.gov.in/sites/default/files/2025-03/Annual%20Report%20Civil%20Aviation%20for%20the%20year%202024-25%20English.pdf)

The annual report provides historical industry context.

As of 31 December 2024:

- Scheduled and scheduled-commuter fleet: 834.
- Non-scheduled fleet: 427.
- Scheduled fleet increased from 771 to 834 during 2024.

These figures belong to a different reporting period and source definition from the October 2026 aircraft snapshot. They are not directly interchangeable.

---

# 6. Key Analytical Findings

## 6.1 Overall Aircraft Fleet Composition

The October 2026 aircraft snapshot contains 1,302 aircraft records.

| Fleet category | Aircraft | Share |
|---|---:|---:|
| Scheduled | 831 | 63.82% |
| Non-scheduled | 471 | 36.18% |
| **Total** | **1,302** | **100%** |

The scheduled fleet is the primary focus of the aircraft-family, manufacturer, operator and age concentration analysis.

This distinction is important because scheduled commercial operations and non-scheduled operations have different operational contexts.

## 6.2 Scheduled Aircraft Family Distribution

The scheduled fleet consists of 831 aircraft grouped into 12 aircraft-family categories.

| Rank | Aircraft family | Count | Share |
|---:|---|---:|---:|
| 1 | Airbus A320 Family | 514 | 61.85% |
| 2 | Boeing 737 Family | 143 | 17.21% |
| 3 | ATR | 70 | 8.42% |
| 4 | Boeing 787 Family | 36 | 4.33% |
| 5 | Dash 8 Family | 23 | 2.77% |
| 6 | Boeing 777 Family | 19 | 2.29% |
| 7 | Embraer | 9 | 1.08% |
| 8 | Boeing (other) | 6 | 0.72% |
| 9 | Airbus (other) | 6 | 0.72% |
| 10 | Cessna | 3 | 0.36% |
| 11 | De Havilland Canada | 1 | 0.12% |
| 12 | Dornier / HAL | 1 | 0.12% |
| | **Total** | **831** | **100%** |

### Major Findings

**Finding 1: Airbus A320 Family dominance**

The Airbus A320 Family represents 514 aircraft, or 61.85% of the scheduled fleet.

This is the largest individual aircraft-family group in the dataset.

**Finding 2: High concentration in the two largest aircraft families**

The Airbus A320 Family and Boeing 737 Family together represent:

- 657 aircraft.
- 79.06% of the scheduled fleet.

**Finding 3: The three largest aircraft families dominate the fleet**

The Airbus A320 Family, Boeing 737 Family and ATR together account for:

- 727 aircraft.
- 87.48% of the scheduled fleet.

### Analytical Interpretation

The fleet has a substantial concentration in a relatively small number of aircraft families.

This provides a useful starting point for prioritising future MRO capability evidence collection.

For example, verified organisation-specific maintenance scope relating to the A320, 737 and ATR families would be particularly relevant to investigate.

However, fleet composition alone does not establish maintenance demand, available MRO capacity or a capability shortage.

---

## 6.3 Manufacturer Distribution

Manufacturer analysis provides another perspective on the scheduled fleet.

| Manufacturer | Aircraft | Share |
|---|---:|---:|
| Airbus | 520 | 62.58% |
| Boeing | 204 | 24.55% |
| ATR | 70 | 8.42% |
| De Havilland Canada | 24 | 2.89% |
| Embraer | 9 | 1.08% |
| Cessna | 3 | 0.36% |
| Dornier / HAL | 1 | 0.12% |
| **Total** | **831** | **100%** |

### Key Findings

- Airbus is the largest manufacturer group, accounting for 62.58%.
- Boeing represents 24.55%.
- Airbus and Boeing together account for 87.13% of the scheduled fleet.
- ATR represents 8.42%.

The manufacturer distribution indicates that aircraft-family and manufacturer-specific capability evidence should be important components of future MRO intelligence.

### Concentration Measurement

The calculated manufacturer-composition HHI is **4,599.52**.

The aircraft-family-composition HHI is **4,222.37**.

These figures describe concentration in the observed scheduled fleet composition.

**They are not MRO provider market-concentration indices and should not be interpreted as evidence of competition or market power.**

---

## 6.4 Airline Operator Concentration

The scheduled fleet distribution by listed operator is:

| Rank | Operator | Aircraft | Share |
|---:|---|---:|---:|
| 1 | IndiGo | 406 | 48.86% |
| 2 | Air India | 180 | 21.66% |
| 3 | Air India Express | 110 | 13.24% |
| 4 | Akasa Air | 43 | 5.17% |
| 5 | SpiceJet | 42 | 5.05% |
| 6 | Alliance Air | 21 | 2.53% |
| 7 | Star Air | 9 | 1.08% |
| 8 | Blue Dart Aviation | 8 | 0.96% |
| 9 | Fly91 | 6 | 0.72% |
| 10 | IndiaOne Air | 3 | 0.36% |
| 11 | Quikjet Cargo | 2 | 0.24% |
| 12 | Skyhop Aviation | 1 | 0.12% |
| | **Total** | **831** | **100%** |

### Key Findings

- IndiGo represents 48.86% of the scheduled fleet.
- Air India represents 21.66%.
- Air India Express represents 13.24%.
- The three largest operators account for 83.75%.
- The five largest operators account for 93.98%.

### Analytical Interpretation

The scheduled fleet is highly concentrated among a small number of listed operators.

This matters when considering future operator-level aviation analytics and the potential importance of operator-specific fleet composition.

However, the operator field does not independently establish aircraft ownership, lessor relationships or the identity of the MRO organisation responsible for maintenance.

---

## 6.5 Scheduled Fleet Age Profile

Fleet age is analysed using year of manufacture, with 2026 as the reference year.

| Manufacturing-age group | Aircraft | Share of total scheduled fleet |
|---|---:|---:|
| 0–5 years | 410 | 49.34% |
| 6–10 years | 140 | 16.85% |
| 11–15 years | 54 | 6.50% |
| 16–20 years | 37 | 4.45% |
| Over 20 years | 14 | 1.68% |
| Unknown | 176 | 21.18% |
| **Total** | **831** | **100%** |

### Key Findings

- 410 aircraft fall within the 0–5-year manufacturing-age group.
- 550 aircraft are within the 0–10-year groups.
- 655 aircraft have known manufacturing-year information.
- 176 aircraft have unknown manufacturing-year information.

Among aircraft with known manufacturing years, approximately 83.97% are 10 years old or younger.

### Analytical Interpretation

The observed fleet contains a substantial proportion of relatively recently manufactured aircraft.

This provides useful fleet-profile context for future research.

However, manufacturing age alone cannot establish maintenance frequency, aircraft reliability, component replacement requirements, failures or maintenance expenditure.

---

# 7. MRO Ecosystem Analysis

## 7.1 Historical MRO Organisation Distribution

The historical DGCA CAR-145 register contains 149 organisation entries as of 10 August 2024.

The regional distribution is:

| Region | Organisations | Share |
|---|---:|---:|
| Northern Region | 59 | 39.60% |
| Western Region | 49 | 32.89% |
| Eastern Region | 15 | 10.07% |
| Bangalore Region | 12 | 8.05% |
| Southern Region | 8 | 5.37% |
| Hyderabad Region | 6 | 4.03% |
| **Total** | **149** | **100%** |

### Key Findings

**Northern Region**

The Northern Region contains 59 listed organisations, representing 39.60% of the historical register.

**Western Region**

The Western Region contains 49 organisations, representing 32.89%.

**Combined regional distribution**

Northern and Western regions together account for:

- 108 organisations.
- 72.49% of the historical listing.

### Analytical Interpretation

The historical organisation listing is concentrated in the Northern and Western DGCA regions.

This is a geographic distribution observation, not a measurement of maintenance capacity.

The number of listed organisations in a region does not establish the number of maintenance slots, hangar capacity, workforce, aircraft-specific approval scope or operational throughput.

---

## 7.2 State-Level Geographic Distribution

State-level classification was developed using available organisation address and PIN-code information.

| State / Union Territory | Candidate assignments |
|---|---:|
| Maharashtra | 29 |
| Delhi | 18 |
| Haryana | 15 |
| Uttar Pradesh | 13 |
| Tamil Nadu | 11 |
| Madhya Pradesh | 10 |
| Karnataka | 9 |
| Gujarat | 5 |
| Telangana | 5 |
| Odisha | 5 |
| West Bengal | 4 |
| Jharkhand | 3 |
| Assam | 2 |
| Uttarakhand | 2 |
| Goa | 2 |
| Rajasthan | 2 |
| Bihar | 1 |
| Chhattisgarh | 1 |
| Kerala | 1 |
| Unresolved | 11 |
| **Total** | **149** |

### Data Quality

- State-assigned candidate records: 138.
- Unresolved records: 11.

The assignments are PIN-derived candidates and have not all been independently verified against facility addresses.

The geographic visualisation uses approximate state-centre coordinates rather than verified facility-level latitude and longitude.

### Important Interpretation

The map represents the geographic distribution of organisation records.

It does not represent the geographic distribution of actual maintenance capacity or aircraft-specific technical capability.

---

# 8. DGCA Register Change Analysis: 2024–2026

AEROSUPPLY INDIA compares the historical 2024 DGCA CAR-145 organisation register with the 2026 register.

The comparison uses organisation-name matching and manual review to distinguish confirmed continuity from uncertain matches.

### Comparison Results

| Comparison classification | Records |
|---|---:|
| Continuing | 78 |
| Probable continuing — verify | 2 |
| Potentially new in 2026 — verify | 81 |
| Potentially absent in 2026 — verify | 69 |
| **Total comparison rows** | **230** |

### Manual Name-Matching Examples

Two candidate matches were manually identified:

| Historical entry | Current entry | Similarity |
|---|---|---:|
| M/s TRANS BHARAT AVIATION (P) LTD | TRANS BHARAT AVIATION (P) LTD | 0.920 |
| M/s lnterGlobe Aviation Ltd.(lndiGo) | INTERGLOBE AVIATION LTD. (INDIGO) | 0.875 |

### Key Findings

- 78 entries were classified as continuing.
- 2 entries were retained as probable continuing matches requiring verification.
- 81 entries were classified as potentially new in 2026.
- 69 entries were classified as potentially absent in 2026.

### Analytical Interpretation

The register comparison provides an overview of name-level continuity and change between two regulatory snapshots.

However:

- Potentially new entries are not confirmed new approvals.
- Potentially absent entries are not confirmed revoked or discontinued approvals.
- Organisation name variations can create false matches or missed matches.
- Regulatory status must be verified against authoritative approval information.

The comparison is intended as a review and intelligence tool, not a definitive regulatory history.

---

# 9. Fleet-to-MRO Capability Dependency Intelligence

## 9.1 Why This Module Matters

One of the central research challenges is determining whether listed MRO organisations have documented technical approval scopes relevant to aircraft operating in India.

A CAR-145 organisation listing identifies an organisation within a regulatory register.

It does not independently establish every aircraft family, engine, component or maintenance activity that the organisation is authorised to maintain.

Therefore, organisation-specific capability evidence is essential.

## 9.2 Capability Evidence Framework

AEROSUPPLY INDIA includes a structured evidence framework designed to record:

| Field | Description |
|---|---|
| Organisation | MRO organisation identifier |
| Approval reference | Approval or certificate reference |
| Approval authority | Authority issuing the approval |
| Approval country | Country of the approval |
| Aircraft type | Aircraft type covered by the evidence |
| Engine type | Engine scope, where applicable |
| Component | Component scope, where applicable |
| Maintenance scope | Documented maintenance activity |
| Base or line | Maintenance classification, where available |
| Evidence source | Official source or document |
| Evidence date | Date associated with the evidence |
| Validity date | Approval validity, where available |
| Verification status | Pending or verified |

## 9.3 Evidence Validation Rules

Only evidence meeting the project's verification requirements contributes to the domestic capability analysis.

The intended criteria include:

- Verification status: `Verified`.
- Approval authority: `DGCA`.
- Approval country: `India`.

Foreign approvals and unverified records must not be treated as verified Indian DGCA capability evidence.

## 9.4 Current Evidence Status

At the current research stage:

| Indicator | Result |
|---|---:|
| Historical approval records | 149 |
| Approval records pending manual verification | 149 |
| Structured capability records | 0 |
| Organisation-specific capability evidence records | 0 |
| Verified Indian DGCA capability evidence records | 0 |

### Critical Research Interpretation

The absence of captured capability evidence does not mean that Indian MRO organisations lack maintenance capabilities.

It means the project has not yet collected and verified the required organisation-specific evidence.

Consequently, actual provider coverage, capability gaps, provider dependency and aircraft-specific maintenance availability cannot yet be concluded.

### Future Analytical Direction

Once verified capability evidence becomes available, the platform can support:

1. Aircraft-family-to-MRO evidence matching.
2. Organisation-level capability coverage analysis.
3. Geographic distribution of documented capability.
4. Evidence-based dependency indicators.
5. Identification of areas requiring further regulatory or operational investigation.

This is the foundation for extending AEROSUPPLY INDIA beyond descriptive fleet and MRO dashboards into evidence-based aviation intelligence.

---

# 10. Dashboard Architecture and Modules

The Streamlit application contains seven principal analytical modules.

## 10.1 Executive Overview

Provides a consolidated view of:

- Total aircraft records.
- Scheduled fleet.
- MRO organisation records.
- Approval records.
- Capability evidence count.

It also communicates the evidence limitations relevant to interpreting the headline metrics.

## 10.2 Fleet Intelligence

Provides:

- Aircraft family distribution.
- Manufacturer distribution.
- Scheduled and non-scheduled fleet filtering.
- Operator concentration.
- Fleet manufacturing-age profile.

The scheduled-fleet view is designed to reconcile to 831 aircraft.

## 10.3 MRO Ecosystem

Provides:

- Historical organisation distribution.
- Organisation-level listing information.
- Regional distribution.
- State assignment and unresolved record indicators.
- Approval-record status.

## 10.4 MRO Geographic Intelligence

Provides:

- Geographic representation of MRO organisation records.
- State-level distribution.
- Regional distribution.
- Location-data quality context.

## 10.5 Fleet–MRO Evidence Analysis

Provides the foundation for:

- Aircraft-family capability matching.
- Organisation-specific evidence analysis.
- Approval-scope review.
- Verified and pending evidence separation.

The current evidence dataset is empty, so capability coverage is not yet established.

## 10.6 Register Changes

Provides:

- Historical/current register comparison.
- Continuing organisation entries.
- Probable name matches.
- Potentially new entries.
- Potentially absent entries.
- Manual verification requirements.

## 10.7 Data Quality

Tracks:

- Missing geographic information.
- Unresolved state assignments.
- Approval verification status.
- Capability evidence completeness.
- Source and reporting-date limitations.

---

# 11. Data Engineering and Technical Architecture

AEROSUPPLY INDIA follows a structured data engineering workflow.

```text
          EXTERNAL DATA SOURCES
                    |
          +---------+----------+
          |                    |
    Aircraft Fleet        DGCA CAR-145
       Dataset              Registers
          |                    |
          +---------+----------+
                    |
                    v
           DATA EXTRACTION
                    |
                    v
          DATA CLEANING AND
             VALIDATION
                    |
                    v
           PYTHON PROCESSING
                    |
                    v
             POSTGRESQL
                    |
          +---------+----------+
          |                    |
      Fleet Analytics     MRO Analytics
          |                    |
          +---------+----------+
                    |
                    v
         CAPABILITY EVIDENCE
              FRAMEWORK
                    |
                    v
          STREAMLIT DASHBOARD
                    |
                    v
        AVIATION INTELLIGENCE
              FINDINGS
```

## 11.1 Python Data Engineering

Python scripts support:

- Aircraft fleet ingestion.
- MRO organisation ingestion.
- DGCA register extraction.
- MRO data cleaning.
- PIN-code validation.
- Geographic classification.
- Register comparison.
- Capability evidence ingestion.
- Analytical processing.

## 11.2 PostgreSQL Database

PostgreSQL provides the structured storage layer.

The project includes tables for:

- `data_sources`
- `mro_organizations`
- `approval_records`
- `approval_capabilities`
- `fleet_snapshots`
- `fleet_aircraft`
- `mro_capability_evidence`

Analytical views include:

- `v_fleet_overview`
- `v_fleet_manufacturer`
- `v_fleet_aircraft_family`
- `v_fleet_aircraft_type`
- `v_mro_region_distribution`
- `v_mro_state_distribution`
- `v_mro_approval_summary`
- `v_mro_data_quality`

## 11.3 Streamlit Application

Streamlit serves as the interactive analytics layer.

It connects to the PostgreSQL database and displays analytical results through charts, tables, metrics and geographic visualisations.

---

# 12. Technology Stack

| Category | Technology |
|---|---|
| Programming language | Python |
| Data manipulation | Pandas |
| Numerical processing | NumPy |
| Relational database | PostgreSQL |
| Database connectivity | SQLAlchemy |
| PostgreSQL driver | Psycopg |
| Dashboard framework | Streamlit |
| Visualisation | Plotly |
| Environment management | Python virtual environment |
| Configuration | python-dotenv |
| Version control | Git and GitHub |

---

# 13. Repository Structure

```text
AEROSUPPLY-INDIA/
│
├── app.py
│
├── src/
│   ├── db_connection.py
│   ├── clean_mro_data.py
│   ├── ingest_fleet_data.py
│   ├── ingest_mro_data.py
│   ├── extract_dgca_2026.py
│   ├── compare_dgca_registers.py
│   ├── evidence_ingestion.py
│   ├── build_analytics.py
│   ├── build_dependency_engine.py
│   ├── propose_locations.py
│   ├── propose_city_locations.py
│   └── ...
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── sql/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# 14. Installation and Local Setup

## Prerequisites

- Python 3.x.
- PostgreSQL.
- Git.
- VS Code or another Python development environment.

## Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AEROSUPPLY-INDIA.git

cd AEROSUPPLY-INDIA
```

## Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Configure Environment Variables

Create a local `.env` file using `.env.example`.

Example configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aerosupply_db
DB_USER=postgres
DB_PASSWORD=your_local_password
```

Never commit `.env` or database credentials to GitHub.

## Step 5: Prepare PostgreSQL

Create the project database:

```sql
CREATE DATABASE aerosupply_db;
```

Run the project's database schema and ingestion scripts in the required order.

The database must contain the tables and views expected by the Streamlit application before launching it.

## Step 6: Run the Application

```bash
streamlit run app.py
```

The local dashboard will be available at:

```text
http://localhost:8501
```

---

# 15. Data Quality and Research Limitations

Data quality is a central part of this project.

The platform does not treat every extracted field as verified information.

### Aircraft Data

- The fleet dataset is a dated snapshot.
- Operator, owner and lessor fields have different meanings.
- Aircraft family classification depends on standardised aircraft model/type information.
- Manufacturing year is unavailable for 176 scheduled aircraft records.

### MRO Data

- The historical register contains 149 entries.
- Eleven records have unresolved PIN-derived state assignments.
- State assignments are candidates based on available geographic information.
- Missing city information must not be interpreted as missing organisational existence.

### Approval and Capability Data

- The 149 historical approval records remain pending manual verification.
- Organisation listings do not independently establish detailed aircraft-specific maintenance scope.
- No verified organisation-specific capability evidence has been populated yet.
- Foreign approval evidence cannot automatically be treated as Indian DGCA approval.

### Register Comparison

- Name similarity is not proof of organisation identity.
- Potential additions and absences require manual regulatory verification.
- The comparison is not a definitive record of approvals granted, suspended or revoked.

### Capacity and Maintenance Demand

The current datasets do not provide:

- Verified maintenance slots.
- Hangar capacity.
- Workforce availability.
- Aircraft-specific operational throughput.
- Maintenance expenditure.
- Aircraft downtime.
- Actual maintenance demand.

Therefore, the platform does not claim to measure actual MRO capacity, maintenance shortages or aircraft downtime.

---

# 16. Future Scope

The next development stages focus on increasing the analytical depth and evidence quality of the platform.

### Phase 1 — Capability Evidence Enrichment

- Collect organisation-specific approval schedules.
- Verify aircraft and engine scope.
- Record approval authority and validity.
- Expand verified evidence coverage.

### Phase 2 — Fleet-to-MRO Matching

- Map scheduled aircraft families to documented MRO capability.
- Identify verified provider coverage.
- Compare capability evidence geographically.
- Distinguish confirmed coverage from unknown coverage.

### Phase 3 — Dependency Intelligence

- Develop evidence-based dependency indicators.
- Examine the distribution of documented capability.
- Identify areas requiring further investigation.
- Incorporate validated operational capacity data when available.

### Phase 4 — Advanced Aviation Intelligence

Potential extensions include:

- Maintenance ecosystem monitoring.
- Aircraft-family-specific MRO intelligence.
- Regulatory approval change monitoring.
- Facility-level geographic intelligence.
- Evidence-backed aviation supply-chain analysis.

---

# 17. Research Contribution

AEROSUPPLY INDIA's contribution is its attempt to connect three analytical dimensions:

**1. Fleet composition**

Understanding which aircraft families and manufacturers make up India's scheduled fleet.

**2. MRO ecosystem distribution**

Understanding where DGCA-listed maintenance organisations are recorded and how the register changes over time.

**3. Documented maintenance capability**

Establishing a structured evidence framework to determine which organisations have verified approval scopes relevant to particular aircraft and components.

The third dimension is especially important: an organisation's presence in a regulatory register should not automatically be interpreted as proof of capability for every aircraft family.

The project therefore treats missing evidence as an information gap to investigate, not as proof of absent capability.

---

# 18. Project Status

| Component | Status |
|---|---|
| Aircraft fleet ingestion | Implemented |
| Fleet composition analytics | Implemented |
| Manufacturer analysis | Implemented |
| Operator concentration analysis | Implemented |
| Fleet age analysis | Implemented |
| Historical MRO register ingestion | Implemented |
| Geographic classification | Implemented with unresolved records |
| Register comparison | Implemented with manual-review categories |
| Capability evidence framework | Implemented |
| Verified capability evidence enrichment | Pending |
| PostgreSQL-backed dashboard | Implemented |
| Public cloud deployment | Planned |

---

# 19. References

1. Directorate General of Civil Aviation — [Domestic CAR-145 Organisation Register](https://public-prd-dgca.s3.ap-south-1.amazonaws.com/InventoryList/aircraft/maintenanceOrgs/Domestic/A%28i%29-Domestic%20CAR%20145%20Org.pdf).
2. Lok Sabha — [Unstarred Question No. 634: Maintenance, Repair and Overhaul Facilities](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/184/AU634_e735hh.pdf?source=lsapps).
3. Ministry of Civil Aviation — [Annual Report 2024–25](https://www.civilaviation.gov.in/sites/default/files/2025-03/Annual%20Report%20Civil%20Aviation%20for%20the%20year%202024-25%20English.pdf).
4. Aircraft registration dataset — [vtaircrafts GitHub Repository](https://github.com/Nik-code/vtaircrafts).

---

# 20. Author and Project
**ANU P S**
**AEROSUPPLY INDIA**

*Aviation Fleet Intelligence & Maintenance Analytics*

**Research direction:** Fleet-to-MRO Capability Dependency Intelligence.

**Core objective:** Turning aviation data into structured maintenance ecosystem intelligence.

---

*This project is an independent academic and portfolio research prototype. It is not an official DGCA platform and does not provide regulatory approval, maintenance certification or operational capacity guarantees.*
