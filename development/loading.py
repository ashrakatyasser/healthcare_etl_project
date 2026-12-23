import csv
import json
from pathlib import Path


def load_outputs(approved, rejected, out_dir: Path):
    """Write the 3 output files and return the summary dict.

    See page 4 of project_brief.pdf for the summary keys.
    """
    out_dir.mkdir(parents=True, exist_ok=True)

    approved_path = out_dir / "approved_claims.csv"

    with open(approved_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = approved[0].keys() if approved else [
            "claim_id", "clinic", "patient_id", "patient_name",
            "test_code", "date", "cost", "tier", "insurer_pays",
            "patient_pays"
        ]

        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(approved)

    rejected_path = out_dir / "rejected_claims.csv"

    with open(rejected_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["claim_id", "clinic", "reason"])
        writer.writerows(rejected)

    unique_patients = set()
    unique_tests = set()

    for claim in approved:
        unique_patients.add(claim["patient_id"])
        unique_tests.add(claim["test_code"])

    payout_by_clinic = {}

    for claim in approved:
        clinic = claim["clinic"]
        payout = claim["insurer_pays"]

        if clinic not in payout_by_clinic:
            payout_by_clinic[clinic] = payout
        else:
            payout_by_clinic[clinic] = round(payout_by_clinic[clinic] + payout, 2)

    total_insurer_payout = round(sum(payout_by_clinic.values(), 0.0), 2)

    summary = {
        "total_approved": len(approved),
        "total_rejected": len(rejected),
        "unique_patients_served": len(unique_patients),
        "unique_tests_performed": sorted(unique_tests),
        "insurer_payout_by_clinic": payout_by_clinic,
        "total_insurer_payout": total_insurer_payout
    }

    summary_path = out_dir / "clinic_summary.json"

    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return summary
