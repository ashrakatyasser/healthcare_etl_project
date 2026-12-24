import json
from pathlib import Path


def load_policies(json_path: Path):
    try:
        with open(json_path, encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}, {}, 0.0

    active_tiers = {
        policy["patient_id"]: policy["tier"]
        for policy in data["policies"]
        if policy["active"] is True
    }
    return active_tiers, data["coverage_rates"], float(data["max_claim_limit"])