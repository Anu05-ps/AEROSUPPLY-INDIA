

# AEROSUPPLY INDIA
### Aviation Fleet Intelligence & Maintenance Analytics

AEROSUPPLY INDIA is an aviation analytics and data-engineering project that brings together aircraft fleet data and public maintenance organisation register information to explore India's aviation fleet structure, the geographic distribution of listed maintenance organisations, and the visibility of aircraft-specific maintenance approval evidence.

The project combines data ingestion, cleaning, relational data modelling, analytical queries, geospatial visualisation and an interactive Streamlit dashboard. Its objective is to turn fragmented aviation records into a structured and traceable analytical workspace.

> **Important:** A maintenance organisation appearing in a public approval register does not, by itself, prove that it is approved to maintain a particular aircraft type or family. The current project database contains no verified aircraft-specific capability evidence. This is an evidence-availability gap, not proof that Indian MROs lack those capabilities.

---

## Table of Contents

1. Project Overview
2. Problem Statement
3. Project Objectives
4. Dashboard Walkthrough
5. Key Analytical Findings
6. Data Sources
7. Data Preparation and Methodology
8. System Architecture
9. Technology Stack
10. Repository Structure
11. Database and Data Model
12. Installation and Setup
13. Configuration
14. Running the Application
15. Data Limitations
16. Future Enhancements
17. Project Status
18. Author

---

## 1. Project Overview

| Attribute | Details |
|---|---|
| Project | AEROSUPPLY INDIA |
| Domain | Aviation Analytics |
| Focus | Fleet Intelligence and MRO Ecosystem Analysis |
| Geography | India |
| Fleet Snapshot | 31 October 2026 |
| Total Aircraft Records | 1,302 |
| Scheduled Fleet | 831 |
| Historical MRO Register | 149 entries (2024 snapshot) |
| 2026 DGCA Register | 161 listed entries |
| Dashboard | Streamlit |
| Database | PostgreSQL |

### Dashboard Navigation

The application is divided into analytical modules to explore different aspects of India's aviation ecosystem.

![Dashboard Navigation](docs/Aero1.png)

---

## 2. Problem Statement

India's aviation ecosystem includes a growing and varied aircraft fleet alongside a network of maintenance, repair and overhaul (MRO) organisations.

Understanding the relationship between fleet composition and the maintenance ecosystem requires more than a list of aircraft or a list of approved organisations.

Some important questions motivate this project:

- What does the scheduled aircraft fleet look like by family, manufacturer and operator?
- How concentrated is the scheduled fleet across aircraft families and operators?
- Where are listed maintenance organisations geographically distributed?
- How have public CAR-145 register snapshots changed between 2024 and 2026?
- Is there structured, verifiable evidence connecting aircraft families to approved Indian maintenance providers?

AEROSUPPLY INDIA explores these questions through data integration, analysis and visualisation.

The project does not claim to determine actual maintenance capacity, provider availability or aircraft-specific capability where the source data does not establish those facts.

---

## 3. Project Objectives

- Build a structured dataset using aircraft and public MRO-register sources.
- Clean and standardise aircraft, operator, organisation, region and state fields.
- Analyse scheduled fleet composition by aircraft family, manufacturer and operator.
- Examine the geographic distribution of listed MRO organisations.
- Compare historical and recent public register snapshots.
- Identify and retain uncertain organisation matches for manual review.
- Track the availability and verification status of aircraft-specific capability evidence.
- Present findings through an interactive analytics dashboard.
- Make data limitations visible to support responsible interpretation.

---

## 4. Dashboard Walkthrough

### 4.1 Executive Overview

The executive overview provides a consolidated snapshot of the aircraft dataset, scheduled fleet, MRO organisation records, approval-register records and captured capability evidence.

![Executive Overview](docs/Aero2.png)

### 4.2 Live Geographic View

The geographic view presents approximate state-centre locations derived from the organisation dataset.

Marker size represents the number of recorded organisations associated with a location. These are approximate visual reference points, not verified organisation premises.

![Live Geographic View](docs/Aero3.png)

### 4.3 Fleet Composition

This section separates scheduled and non-scheduled aircraft and compares the scheduled fleet by manufacturer.

![Fleet Composition](docs/Aero4.png)

### 4.4 MRO Geographic Distribution

This module summarises the historical organisation list by DGCA region.

![MRO Geographic Distribution](docs/Aero5.png)

### 4.5 Fleet Intelligence

The fleet analytics module provides a filterable view of aircraft records and summarises the selected fleet category.

![Fleet Intelligence](docs/Aero6.png)

### 4.6 Aircraft Family and Manufacturer Analysis

Aircraft-family counts and manufacturer share help identify the structure and concentration of the scheduled fleet.

![Family and Manufacturer Mix](docs/Aero7.png)

### 4.7 Operator Concentration

The operator view compares scheduled aircraft counts by listed operator.

The operator field should not be interpreted as a statement of aircraft ownership, leasing arrangements or maintenance responsibility.

![Operator Concentration](docs/Aero8.png)

### 4.8 MRO Ecosystem Intelligence

This module presents the historical organisation list, state assignment status and regional distribution.

State-level assignments are derived from available location information and should be treated as reviewable classifications where not independently verified.

![MRO Ecosystem Intelligence](docs/Aero9.png)

### 4.9 Geospatial Intelligence

The geospatial module supports exploration by DGCA region and recorded state, with organisation counts and an approximate geographic network view.

![Geospatial Intelligence Filters](docs/Aero10.png)

![India MRO Geographic Network](docs/Aero11.png)

![Recorded Organisation Distribution](docs/Aero12.png)

### 4.10 Fleet-to-MRO Capability Dependency Intelligence

This module is designed to compare the scheduled fleet with verified aircraft-specific maintenance approval evidence.

At the current stage, no verified Indian DGCA aircraft-specific capability records have been captured in the database.

This result must be interpreted as an evidence gap. It does not establish that no MRO provider has the relevant capability.

![Capability Intelligence](docs/Aero13.png)

The family-level view makes the current evidence status visible alongside scheduled aircraft counts.

![Scheduled Fleet by Family and Verified Providers](docs/Aero14.png)

### 4.11 DGCA Register Intelligence

The register comparison module compares the 2024 and 2026 source snapshots.

Potentially new, potentially absent and probable matches are retained as review categories rather than treated as confirmed regulatory changes.

![DGCA Register Comparison](docs/Aero15.png)

### 4.12 Data Quality and Evidence Gaps

The data-quality module highlights missing location fields and the current status of capability evidence.

![Data Quality and Evidence Gaps](docs/Aero16.png)

---

## 5. Key Analytical Findings

The following figures describe the source snapshots analysed by the project. They are dataset-level findings, not estimates of market share, maintenance demand or operational capacity.

### 5.1 Fleet Dataset

- **1,302** aircraft records analysed.
- **831** records in the scheduled fleet baseline.
- **471** records classified as non-scheduled.
- Fleet baseline uses the 31 October 2026 snapshot.

### 5.2 Scheduled Fleet Composition

| Aircraft Family | Aircraft | Share |
|---|---:|---:|
| Airbus A320 Family | 514 | 61.85% |
| Boeing 737 Family | 143 | 17.21% |
| ATR | 70 | 8.42% |
| Boeing 787 Family | 36 | 4.33% |
| Dash 8 Family | 23 | 2.77% |
| Boeing 777 Family | 19 | 2.29% |
| Embraer | 9 | 1.08% |
| Boeing (other) | 6 | 0.72% |
| Airbus (other) | 6 | 0.72% |
| Cessna | 3 | 0.36% |
| De Havilland Canada | 1 | 0.12% |
| Dornier / HAL | 1 | 0.12% |
| **Total** | **831** | **100%** |

The Airbus A320 and Boeing 737 families together account for **79.06%** of the scheduled fleet in this dataset.

### 5.3 Manufacturer Distribution

| Manufacturer | Aircraft | Share |
|---|---:|---:|
| Airbus | 520 | 62.58% |
| Boeing | 204 | 24.55% |
| ATR | 70 | 8.42% |
| De Havilland Canada | 24 | 2.89% |
| Embraer | 9 | 1.08% |
| Cessna | 3 | 0.36% |
| Dornier / HAL | 1 | 0.12% |

Airbus and Boeing together account for **87.13%** of the scheduled fleet records.

### 5.4 Operator Distribution

| Listed Operator | Aircraft | Share |
|---|---:|---:|
| IndiGo | 406 | 48.86% |
| Air India | 180 | 21.66% |
| Air India Express | 110 | 13.24% |
| Akasa Air | 43 | 5.17% |
| SpiceJet | 42 | 5.05% |
| Alliance Air | 21 | 2.53% |
| Star Air | 9 | 1.08% |
| Blue Dart Aviation | 8 | 0.96% |
| Fly91 | 6 | 0.72% |
| IndiaOne Air | 3 | 0.36% |
| Quikjet Cargo | 2 | 0.24% |
| Skyhop Aviation | 1 | 0.12% |

The three largest listed operators account for **83.75%** of the scheduled fleet records.

### 5.5 Fleet Age Data Availability

Manufacturing-year information is available for 655 of the 831 scheduled aircraft records.

| Manufacturing Age | Aircraft |
|---|---:|
| 0–5 years | 410 |
| 6–10 years | 140 |
| 11–15 years | 54 |
| 16–20 years | 37 |
| Over 20 years | 14 |
| Unknown | 176 |

The 0–10-year group represents **550 aircraft**, or **66.19%** of the full scheduled fleet and **83.97%** of records with known manufacturing year.

Manufacturing year is not the same as delivery date or date of entry into service.

### 5.6 MRO Register and Geographic Analysis

- Historical 2024 source register: **149** organisation entries.
- **138** records passed the project's basic state-assignment checks.
- **11** records remained unresolved.
- The 2026 DGCA source snapshot contains **161** listed organisation entries.

The 2024 regional distribution:

| DGCA Region | Organisations |
|---|---:|
| Northern Region | 59 |
| Western Region | 49 |
| Eastern Region | 15 |
| Bangalore Region | 12 |
| Southern Region | 8 |
| Hyderabad Region | 6 |
| **Total** | **149** |

Northern and Western regions together account for approximately **72.5%** of the historical entries.

### 5.7 2024–2026 Register Comparison

The reviewed comparison contains 230 comparison records.

| Review Category | Records |
|---|---:|
| Exact continuing matches | 78 |
| Probable continuing matches — verify | 2 |
| Potentially new in 2026 — verify | 81 |
| Potentially absent in 2026 — verify | 69 |

The last two categories are candidate differences, not confirmed additions or removals. Organisation-name changes, formatting differences and source extraction variations require manual review.

### 5.8 Aircraft-Specific Capability Evidence

The current database contains **zero verified Indian DGCA aircraft-specific capability records**.

The project therefore does not calculate verified provider coverage or claim that a particular aircraft family has sufficient or insufficient MRO capacity.

---

## 6. Data Sources

### Aircraft Fleet Data

- Source repository: [vtaircrafts](https://github.com/Nik-code/vtaircrafts)
- Source file: `data/latest/aircraft.csv`
- Snapshot date used: **31 October 2026**
- Records analysed: **1,302**

The dataset is used for fleet classification and descriptive analysis. Its classifications and fields are subject to the source repository's definitions and update process.

### Historical MRO Register

The historical organisation list was extracted from the annexure to **Lok Sabha Unstarred Question No. 634**, answered on **6 February 2025**, with the annexure list stated as of **10 August 2024**.

- Extracted entries: 149
- Basic checks passed: 138
- Missing PIN codes: 11

### 2026 DGCA Register

The project also uses a DGCA CAR-145 organisation-register snapshot dated **2 October 2026**.

- Extracted listed entries: 161
- Repeated entries are not automatically treated as separate organisations or silently deduplicated.
- Source entries are retained for review where identity is uncertain.

Always consult the original source documents for authoritative and current regulatory information. This project is an analytical representation of captured snapshots, not a substitute for DGCA records.

---

## 7. Data Preparation and Methodology

The project workflow includes the following stages:

1. **Source acquisition** — collect the aircraft dataset and public MRO-register snapshots.
2. **Extraction** — extract organisation and register fields from source documents.
3. **Standardisation** — normalise names, categories, operator labels and geographic fields where appropriate.
4. **Validation** — check record counts, duplicate identifiers, missing fields and basic data consistency.
5. **Geographic classification** — assign candidate states using available address and PIN-code information; retain unresolved records for review.
6. **Register comparison** — compare organisation names across snapshots and separate exact matches from probable or uncertain matches.
7. **Evidence tracking** — distinguish an organisation's presence in a register from verified aircraft-specific approval evidence.
8. **Storage and analysis** — load structured data into PostgreSQL and use Python/SQL for analysis.
9. **Visualisation** — present analytical summaries and filters through Streamlit and Plotly.

### Register Comparison Rule

Name similarity is useful for identifying possible matches, but it is not sufficient to confirm that two entries represent the same legal organisation.

Potential matches and differences remain flagged for manual verification.

### Capability Evidence Rule

Only records satisfying the project's verification criteria should contribute to domestic capability analysis.

Relevant criteria include:

- Approval authority: DGCA
- Approval country: India
- Verification status: Verified
- A documented aircraft-specific capability association

An organisation's appearance in a CAR-145 register alone does not satisfy the aircraft-specific capability requirement.

---

## 8. System Architecture

The application follows this high-level workflow:

```text
Public Aviation Data Sources
            |
            v
Data Extraction and Ingestion
            |
            v
Cleaning, Standardisation and Validation
            |
            v
Structured PostgreSQL Database
            |
            v
Python and SQL Analytical Layer
            |
            v
Streamlit Application
            |
            v
Interactive Plotly Charts, Tables and Maps
```

The architecture separates source data, processed analytical records, database storage and dashboard presentation.

This supports traceability and makes it easier to improve the dataset without mixing raw source material with dashboard logic.

---

## 9. Technology Stack

| Layer | Tools |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Database | PostgreSQL |
| Database Connectivity | SQLAlchemy, Psycopg |
| Dashboard | Streamlit |
| Visualisation | Plotly |
| Configuration | python-dotenv |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git and GitHub |

---

## 10. Repository Structure

```text
AEROSUPPLY-INDIA/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── Aero1.png
│   ├── Aero2.png
│   ├── Aero3.png
│   ├── ...
│   └── Aero16.png
│
├── notebooks/
│
└── src/
    ├── data preparation scripts
    ├── database connection utilities
    ├── analytical processing scripts
    └── supporting project modules
```

Raw source files and local credentials should not be committed to the public repository unless their licences and sensitivity have been checked.

The `.env` file and virtual environment should remain excluded through `.gitignore`.

---

## 11. Database and Data Model

PostgreSQL is used as the structured storage layer for the project.

The database supports:

- Aircraft fleet records.
- Aircraft family and manufacturer classification.
- Operator-level fleet analysis.
- MRO organisation records.
- Geographic classification and review status.
- Historical and current register comparison.
- Approval-register information.
- Aircraft-specific capability evidence and verification status.

The project distinguishes between organisation records, approval records and verified capability evidence so that a public register entry is not incorrectly interpreted as proof of aircraft-specific maintenance capability.

---

## 12. Installation and Setup

### Prerequisites

Install the following before running the application:

- Python 3.10 or later
- PostgreSQL
- Git
- Visual Studio Code or another code editor

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anu05-ps/AEROSUPPLY-INDIA.git
cd AEROSUPPLY-INDIA
```

### Step 2: Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the dependency file is not yet present or complete, install the core packages:

```bash
pip install pandas numpy streamlit plotly sqlalchemy "psycopg[binary]" python-dotenv
```

### Step 4: Create the PostgreSQL Database

Create a local PostgreSQL database:

```sql
CREATE DATABASE aerosupply_db;
```

Use the database name and credentials configured for your own PostgreSQL installation.

### Step 5: Configure Environment Variables

Create a `.env` file in the project root. Use the variable names expected by the database connection module in your local version of the project.

Example:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aerosupply_db
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
```

Do not commit `.env` or publish database passwords.

If `src/db_connection.py` uses a single database URL instead of separate fields, configure the variable name expected by that module.

### Step 6: Prepare the Data

Place the required source files in the appropriate raw-data directory and run the project's data preparation scripts in the intended order.

The dashboard depends on the relevant database tables and processed records being available. Cloning the repository alone does not automatically create or populate the local database.

---

## 13. Configuration

Before running the dashboard, verify:

- PostgreSQL is running.
- The database exists.
- The configured username and password are correct.
- The database connection module reads the expected environment variables.
- Required tables and data have been loaded.
- The `.env` file is not tracked by Git.

Keep environment-specific settings outside the source code.

---

## 14. Running the Application

From the project root, with the virtual environment activated and database configured:

```bash
streamlit run app.py
```

Streamlit will display a local URL, usually:

```text
http://localhost:8501
```

Open the URL in a browser to explore the dashboard.

If the application reports a database connection error, check the PostgreSQL service, database name, credentials, environment-variable names and whether the required tables have been created and populated.

---

## 15. Data Limitations and Responsible Interpretation

This project is an evolving research and portfolio implementation. The following limitations are important:

1. **Snapshot-based data:** Fleet and register figures refer to the source snapshots described above. They should not be presented as live operational counts.
2. **Register listing is not capability proof:** A CAR-145 listing does not by itself identify every aircraft type or family an organisation is approved to maintain.
3. **Capability evidence is incomplete:** No verified Indian DGCA aircraft-specific capability records have been captured in the current database. This prevents reliable provider-coverage or dependency conclusions.
4. **Geographic approximations:** State-centre coordinates are used for visualisation where exact organisation coordinates are unavailable. They do not represent verified facility addresses.
5. **State assignment:** Some state classifications are inferred from address or PIN-code information and require manual validation.
6. **Register matching:** Similar organisation names can refer to the same organisation, different organisations or changed legal names. Probable matches and potential differences require review.
7. **Operator field:** The listed operator is not necessarily the aircraft owner, lessor or maintenance provider.
8. **Fleet age:** Manufacturing year is not the same as delivery date, entry-into-service date or maintenance condition.
9. **No capacity inference:** The available data does not establish MRO slots, throughput, hangar capacity, workforce availability, maintenance cost, turnaround time or spare-parts availability.

The dashboard should be used for structured exploration and hypothesis generation, not as a source of operational, commercial or regulatory decisions without further verification.

---

## 16. Future Enhancements

Planned areas for further development include:

- Collect and validate aircraft-specific capability evidence from authoritative approval documentation.
- Add source-document references and verification dates to capability records.
- Improve organisation identity resolution across register snapshots.
- Validate state and facility locations against authoritative address information.
- Expand aircraft-family and approval-scope mapping.
- Add scheduled data-refresh and change-detection workflows.
- Improve data lineage, audit history and record-level traceability.
- Add further analytical views when reliable data becomes available.
- Evaluate deployment using a hosted database and secure application secrets.

These enhancements depend on source availability, data permissions and the ability to verify records reliably.

---

## 17. Project Status

**AEROSUPPLY INDIA is an evolving aviation analytics and data-engineering portfolio project.**

The current implementation includes:

- Aircraft fleet analysis.
- MRO register extraction and comparison.
- Geographic exploration.
- Data-quality checks.
- PostgreSQL-backed analytical workflow.
- Interactive Streamlit dashboard.

Aircraft-specific capability evidence collection and verification remain important next steps.

The project deliberately exposes this limitation instead of presenting unverified capability claims.

---

## 18. Author
**ANU PS**

**AEROSUPPLY INDIA**  
Developed as an independent aviation analytics and data-engineering portfolio project.

**GitHub Repository:**  
[Anu05-ps/AEROSUPPLY-INDIA](https://github.com/Anu05-ps/AEROSUPPLY-INDIA)

---

*This project is intended for educational, analytical and portfolio demonstration purposes. Always refer to the relevant official source documents and authorities for current regulatory information.*

