def clean_name(raw: str) -> str:
    """Trim, collapse internal spaces and convert to Title Case."""
    return " ".join(raw.split()).title()


def clean_code(raw: str) -> str:
    """Normalize identifiers such as patient_id and test_code."""
    return raw.strip().upper()