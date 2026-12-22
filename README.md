# AEROSUPPLY INDIA
### Aviation Fleet Intelligence & Maintenance Analytics

An end-to-end aviation analytics project exploring India's aircraft fleet, DGCA-listed maintenance organisation landscape, geographic distribution, approval-register changes, and aircraft-specific MRO capability evidence.

---

## 1. Project Overview

AEROSUPPLY INDIA is an aviation intelligence and analytics platform developed to bring structure and visibility to publicly available Indian aviation fleet and maintenance organisation data.

The project combines aircraft fleet analysis with maintenance organisation register analysis to explore an important industry question:

**How can we understand India's aircraft fleet and its maintenance ecosystem using structured, traceable data?**

The platform provides interactive dashboards covering fleet composition, operator concentration, MRO geographic distribution, register changes, data quality, and capability-evidence tracking.

> A listing in an approval register does not, by itself, establish aircraft-specific maintenance capability.

---

## 2. Project Objectives

- Analyse India's scheduled and non-scheduled aircraft fleet.
- Understand aircraft-family and manufacturer concentration.
- Examine the distribution of aircraft across listed operators.
- Analyse the geographic distribution of DGCA-listed CAR-145 organisations.
- Compare historical and current approval-register snapshots.
- Identify data-quality issues and unresolved records.
- Build a structured framework for tracking verified aircraft-specific MRO capability evidence.
- Present findings through an interactive aviation analytics dashboard.

---

## 3. Key Findings

### Aircraft Fleet Intelligence

| Metric | Finding |
|---|---:|
| Total aircraft records | 1,302 |
| Scheduled aircraft | 831 |
| Non-scheduled aircraft | 471 |
| Airbus A320 family | 514 |
| A320 family share of scheduled fleet | 61.85% |
| Top two aircraft families' combined share | 79.06% |
| IndiGo scheduled aircraft | 406 |
| Top three operators' combined share | 83.75% |

### MRO Ecosystem Intelligence

| Metric | Finding |
|---|---:|
| Historical 2024 MRO register entries | 149 |
| Current 2026 DGCA register entries | 161 |
| Historical records passing basic checks | 138 |
| Historical records with missing PIN codes | 11 |
| Verified aircraft-specific capability records captured | 0 |

**Important interpretation:** Zero verified capability records in the project's current database represents an evidence gap, not proof that Indian MRO organisations lack the relevant capabilities.

### Register Comparison

The 2024 and 2026 register snapshots were compared using organisation-name matching and review categories.

| Comparison category | Records |
|---|---:|
| Exact continuing matches | 78 |
| Probable continuing matches – verify | 2 |
| Potentially new in 2026 – verify | 81 |
| Potentially absent in 2026 – verify | 69 |
| Total comparison records | 230 |

Potentially new and potentially absent records are candidates for manual verification, not confirmed additions or removals.

---

## 4. Dashboard Walkthrough

The platform is organised into interactive modules for fleet intelligence, MRO ecosystem analysis, geographic intelligence, capability evidence, register comparison, and data governance.

### 4.1 Application Navigation

The dashboard provides dedicated navigation for each analytical module.

![Application Navigation](docs/Aero1.png)

### 4.2 Executive Overview

A consolidated snapshot of aircraft records, scheduled fleet, MRO organisations, approval records, and captured capability evidence.

![Executive Overview](docs/Aero2.png)

### 4.3 Live Geographic View

An overview of the recorded MRO organisation network using approximate state-centre reference locations.

Marker size represents the number of recorded organisations. These locations are not verified organisation premises.

![Live Geographic View](docs/Aero3.png)

### 4.4 Fleet Composition

A comparison of scheduled and non-scheduled aircraft, together with the scheduled fleet's manufacturer distribution.

![Fleet Composition](docs/Aero4.png)

### 4.5 Fleet Intelligence

An interactive fleet analysis module with aircraft category selection and summary metrics.

![Fleet Intelligence](docs/Aero5.png)

### 4.6 Aircraft Family and Manufacturer Mix

Explores aircraft-family distribution and manufacturer concentration across the scheduled fleet.

![Aircraft Family and Manufacturer Mix](docs/Aero6.png)

### 4.7 Operator Concentration

Examines the distribution of scheduled aircraft across listed operators.

![Operator Concentration](docs/Aero7.png)

### 4.8 MRO Ecosystem Intelligence

Provides an overview of the historical maintenance organisation dataset, regional distribution, and recorded state information.

![MRO Ecosystem Intelligence](docs/Aero8.png)

### 4.9 MRO Geographic Intelligence

Allows users to explore the recorded geographic distribution using DGCA region and state filters.

![MRO Geographic Intelligence](docs/Aero9.png)

### 4.10 India MRO Geographic Network

Visualises the approximate geographic distribution of recorded maintenance organisations across India.

![India MRO Geographic Network](docs/Aero10.png)

### 4.11 MRO Distribution Analysis

Presents state-level organisation counts and the distribution of organisations across DGCA regions.

![MRO Distribution Analysis](docs/Aero11.png)

### 4.12 Fleet-to-MRO Capability Dependency Intelligence

Introduces an analytical framework for examining scheduled aircraft families against verified Indian DGCA aircraft-specific maintenance approval evidence.

![Fleet-to-MRO Capability Dependency Intelligence](docs/Aero12.png)

### 4.13 Fleet-to-MRO Evidence View

Displays scheduled aircraft families alongside the number of captured verified providers. The current evidence dataset contains no verified provider records.

![Fleet-to-MRO Evidence View](docs/Aero13.png)

### 4.14 DGCA Register Intelligence

Compares the historical 2024 and 2026 CAR-145 register snapshots, separating exact matches from records requiring further verification.

![DGCA Register Intelligence](docs/Aero14.png)

### 4.15 Data Quality and Evidence Gaps

Highlights missing information, unresolved state assignments, and the absence of captured verified capability evidence.

![Data Quality and Evidence Gaps](docs/Aero15.png)

### 4.16 Additional Dashboard View

![Additional Dashboard View](docs/Aero16.png)

---

## 5. Data Sources

The project uses publicly available aviation data and regulatory register information.

### Aircraft Fleet Dataset

- Source repository: [VT Aircrafts](https://github.com/Nik-code/vtaircrafts)
- Dataset: `aircraft.csv`
- Snapshot used: 31 October 2026
- Records analysed: 1,302

### DGCA Maintenance Organisation Register

- Historical source: Lok Sabha Unstarred Question No. 634, answered 6 February 2025.
- Historical register reference date: 10 August 2024.
- Current source: DGCA CAR-145 organisation register dated 2 October 2026.

The two register snapshots are treated as separate source versions and are compared with manual-review categories.

---

## 6. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| Database | PostgreSQL |
| Database integration | SQLAlchemy, Psycopg |
| Dashboard | Streamlit |
| Visualisation | Plotly |
| Configuration | Python-dotenv |
| Development | VS Code, Jupyter Notebook |
| Version control | Git, GitHub |

---

## 7. Project Structure

```text
AEROSUPPLY-INDIA/
│
├── data/
│   └── raw/
│
├── docs/
│   ├── Aero1.png
│   ├── Aero2.png
│   ├── Aero3.png
│   ├── Aero4.png
│   ├── Aero5.png
│   ├── Aero6.png
│   ├── Aero7.png
│   ├── Aero8.png
│   ├── Aero9.png
│   ├── Aero10.png
│   ├── Aero11.png
│   ├── Aero12.png
│   ├── Aero13.png
│   ├── Aero14.png
│   ├── Aero15.png
│   └── Aero16.png
│
├── notebooks/
│
├── reports/
│
├── sql/
│
├── src/
│
├── requirements.txt
├── app.py
└── README.md
```

*The tree above highlights the main project folders and dashboard screenshots. Keep any additional existing source files and folders in your repository.*

---

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or later
- PostgreSQL
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anu05-ps/AEROSUPPLY-INDIA.git
cd AEROSUPPLY-INDIA
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root and configure your local PostgreSQL connection using the variable names expected by the database connection module.

Do not commit database passwords or other credentials to GitHub.

### Step 5: Configure PostgreSQL

Create the project database and configure the required tables using the SQL scripts and database setup instructions in the repository.

### Step 6: Run the Dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

---

## 9. Data Processing and Governance

The project includes data validation and review steps to improve the reliability of the analytical outputs.

Key considerations include:

- Registration-level uniqueness checks in the aircraft dataset.
- Missing-value checks for MRO organisation records.
- PIN-code and state-assignment review.
- Organisation-name normalisation for register comparison.
- Manual verification categories for uncertain matches.
- Separation of listed approval records from verified capability evidence.

Geographic points based on state-centre coordinates are approximate reference locations. They should not be interpreted as exact MRO facility addresses.

---

## 10. Limitations

The project is an evolving research and portfolio prototype.

Current limitations include:

1. Public aircraft register data does not necessarily establish aircraft operational status in real time.
2. Manufacturing year is not the same as delivery date or entry-into-service date.
3. The MRO geographic analysis uses approximate state-centre locations where exact facility coordinates are unavailable.
4. Organisation-name matching requires manual verification for uncertain cases.
5. Public approval-register entries do not automatically provide aircraft-specific maintenance scope.
6. No verified aircraft-specific capability evidence has yet been captured in the current database.
7. The analysis does not claim to measure actual MRO capacity, maintenance slots, aircraft downtime, or maintenance costs.

---

## 11. Future Scope

Planned improvements include:

- Expanding the verified aircraft-specific capability evidence dataset.
- Improving organisation-level identity resolution across register snapshots.
- Adding more detailed MRO facility-level geographic information.
- Incorporating additional validated aviation data sources.
- Developing more comprehensive fleet-to-MRO analytical comparisons.
- Improving data refresh and validation workflows.
- Exploring evidence-based maintenance ecosystem decision-support indicators.

---

## 12. Project Value

AEROSUPPLY INDIA demonstrates how data engineering, database design, analytics, and interactive visualisation can be combined to investigate a real-world aviation industry problem.

Rather than presenting fleet statistics alone, the project connects aircraft fleet composition with the maintenance organisation landscape and makes the distinction between regulatory listing and verified aircraft-specific capability explicit.

---

## 13. Author

**Developed by:** Anu P S

**Project:** AEROSUPPLY INDIA – Aviation Fleet Intelligence & Maintenance Analytics

**GitHub Repository:**  
https://github.com/Anu05-ps/AEROSUPPLY-INDIA

---

*This project is an independent aviation analytics research and portfolio initiative. It is not an official DGCA system and does not represent regulatory endorsement or certification.*