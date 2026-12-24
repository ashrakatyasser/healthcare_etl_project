
import csv
import json
from pathlib import Path
from development.helpers import clean_code


def extract_claims(raw_dir: Path):
    """Read every clinic_*.csv file and return one combined list of rows."""
    claims = []
    for csv_path in sorted(raw_dir.glob("clinic_*.csv")):
        # "clinic_cairo-v2" -> "Cairo"
        clinic = csv_path.stem.replace("clinic_", "", 1).split("-")[0].title()
        with open(csv_path, newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                row["clinic"] = clinic
                claims.append(row)
    return claims


def load_policies(json_path: Path):
    try:
        with open(json_path, encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}, {}, 0.0

    active_tiers = {
         clean_code(policy["patient_id"]): policy["tier"].strip().upper()
         for policy in data["policies"]
         if policy["active"] is True
    }
    return active_tiers, data["coverage_rates"], float(data["max_claim_limit"])
