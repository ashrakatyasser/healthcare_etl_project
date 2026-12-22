import json
from pathlib import Path


def load_policies(json_path: Path):
    """Return (active_tiers, coverage_rates, max_limit).

    Returns ({}, {}, 0.0) if the file is missing or is not valid JSON.
    """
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


def test_load_policies():
    from tempfile import TemporaryDirectory

    sample = {
        "coverage_rates": {"GOLD": 0.9},
        "max_claim_limit": 3000,
        "policies": [
            {"patient_id": "P001", "tier": "GOLD", "active": True},
            {"patient_id": "P005", "tier": "SILVER", "active": False},
        ],
    }

    with TemporaryDirectory() as tmp:
        folder = Path(tmp)

        good_file = folder / "good.json"
        good_file.write_text(json.dumps(sample), encoding="utf-8")
        assert load_policies(good_file) == ({"P001": "GOLD"}, {"GOLD": 0.9}, 3000.0)

        assert load_policies(folder / "missing.json") == ({}, {}, 0.0)

        bad_file = folder / "bad.json"
        bad_file.write_text('{"policies": [', encoding="utf-8")
        assert load_policies(bad_file) == ({}, {}, 0.0)


if __name__ == "__main__":
    test_load_policies()
    print("load_policies tests passed!")