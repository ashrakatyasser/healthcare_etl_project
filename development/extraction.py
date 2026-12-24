import csv
from pathlib import Path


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