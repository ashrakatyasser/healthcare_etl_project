# NileCare Healthcare Claims ETL Pipeline

## Project Overview

NileCare Healthcare Claims ETL Pipeline is a Pure Python Data Engineering project that processes medical insurance claims submitted by multiple clinics.

The pipeline extracts raw claims from CSV files, validates and cleans the data, checks insurance policies, removes duplicate claims, calculates insurance and patient payments, and generates output reports.

## Project Objectives

- Extract claims from multiple clinic CSV files.
- Load insurance policies and coverage rates from a JSON file.
- Clean patient names and normalize identifiers.
- Validate insurance policies and claim costs.
- Detect and reject duplicate claims.
- Split approved claim costs between the insurer and the patient.
- Generate approved and rejected claims reports.
- Produce an executive summary in JSON format.

## Project Structure

```text
healthcare_etl_project/
│
├── data/
│   └── raw/
│       ├── clinic_cairo-v2.csv
│       ├── clinic_fayoum-v2.csv
│       └── insurance_policies.json
│
├── development/
│   ├── __init__.py
│   ├── helpers.py
│   ├── extraction.py
│   ├── transformation.py
│   └── loading.py
│
├── output/
│   ├── approved_claims.csv
│   ├── rejected_claims.csv
│   └── clinic_summary.json
│
├── healthcare_etl.py
├── test_person2.py
└── README.md
```

## ETL Pipeline Workflow

### 1. Extract

- Read all `clinic_*.csv` files using `csv.DictReader`.
- Extract insurance policies from `insurance_policies.json`.
- Identify the clinic name from each CSV filename.

### 2. Transform

Apply data cleaning and validation rules:

1. Check whether the patient has an active insurance policy.
2. Validate that the claim cost is a positive numeric value.
3. Ensure the cost does not exceed the maximum claim limit.
4. Detect duplicate claims based on patient ID, test code, and date.
5. Normalize patient names and test codes.
6. Calculate insurer and patient payments based on the coverage tier.

**Coverage Rates:**

| Coverage Tier | Insurer Coverage |
|---|---:|
| GOLD | 90% |
| SILVER | 75% |
| BASIC | 50% |

Rejected claims are stored with clear rejection reasons.

### 3. Load

Generate three output files:

| File | Description |
|---|---|
| `approved_claims.csv` | Approved claims with payment details |
| `rejected_claims.csv` | Rejected claims and rejection reasons |
| `clinic_summary.json` | Financial and operational summary |

## Technologies Used

- Python 3
- CSV
- JSON
- pathlib
- Data Structures (Lists, Dictionaries, Sets)
- Exception Handling

## How to Run

### Prerequisites

- Python 3.10 or later.
- Git (optional, for repository management).

No external Python packages are required.

### 1. Clone the Repository

```bash
git clone <https://github.com/ashrakatyasser/healthcare_etl_project.git>
cd healthcare_etl_project
```

### 2. Run the ETL Pipeline

```bash
python healthcare_etl.py
```

The pipeline automatically reads the input files, processes the claims, and creates the `output/` directory with the generated reports.

### 3. Run Additional Tests

```bash
python test_person2.py
```

## Current Execution Results

Using the provided v2 dataset (40 claims):

| Metric | Result |
|---|---:|
| Total Claims | 40 |
| Approved Claims | 23 |
| Rejected Claims | 17 |
| Unique Patients Served | 5 |
| Unique Tests Performed | 10 |
| Total Insurer Payout | 9,733.00 |

## Project Notes

- The pipeline uses modular functions to separate extraction, transformation, and loading responsibilities.
- Output directories are created automatically using `pathlib`.
- Validation and transformation logic are implemented using pure Python.

---
