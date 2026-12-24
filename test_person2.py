import tempfile
from pathlib import Path

from development.extraction import extract_claims
from development.helpers import clean_code, clean_name

assert clean_name("  ahmed   hassan  ") == "Ahmed Hassan"
assert clean_name("SARA  mahmoud") == "Sara Mahmoud"
assert clean_code("  cbc ") == "CBC"
assert clean_code("p001") == "P001"

HEADER = "claim_id,patient_id,patient_name,test_code,cost,date\n"

with tempfile.TemporaryDirectory() as folder:
    raw_dir = Path(folder)
    assert extract_claims(raw_dir) == []

    (raw_dir / "clinic_fayoum-v2.csv").write_text(
        HEADER + "CLM-201,P002,sara,cbc,240,2026-12-16\n", encoding="utf-8")
    (raw_dir / "clinic_cairo-v2.csv").write_text(
        HEADER + "CLM-101,P001,ahmed,cbc,abc,2026-12-15\n", encoding="utf-8-sig")

    rows = extract_claims(raw_dir)

assert [r["clinic"] for r in rows] == ["Cairo", "Fayoum"]
assert rows[0]["claim_id"] == "CLM-101"
assert rows[0]["cost"] == "abc"  # extraction doesn't validate

print("All Person 2 tests passed!")