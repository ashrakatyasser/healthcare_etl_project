"""NileCare Healthcare Claims ETL Pipeline."""
from pathlib import Path

from development.extraction import extract_claims, load_policies
from development.helpers import clean_code, clean_name
from development.loading import load_outputs
from development.transformation import parse_positive_cost, transform_claims


def run_pipeline(base: Path):
    """Extract -> Transform -> Load. Return the summary dict."""

   
    raw_dir = base / "data" / "raw"
    policy_path = raw_dir / "insurance_policies.json"
    out_dir = base / "output"

    
    active_tiers, coverage_rates, max_limit = load_policies(policy_path)

   
    raw_rows = extract_claims(raw_dir)

   
    approved, rejected = transform_claims(
        raw_rows, active_tiers, coverage_rates, max_limit
    )

  
    summary = load_outputs(approved, rejected, out_dir)

    return summary




if __name__ == "__main__":
    assert clean_name(" ahmed hassan ") == "Ahmed Hassan"
    assert clean_code(" cbc ") == "CBC"
    assert parse_positive_cost("250.50") == 250.5
    assert parse_positive_cost("-10") is None
    assert parse_positive_cost("abc") is None

    summary = run_pipeline(Path(__file__).parent)
    assert summary["total_approved"] == 23
    assert summary["total_rejected"] == 17
    assert summary["total_insurer_payout"] == 9733.0
    print("All ETL pipeline tests passed!")
