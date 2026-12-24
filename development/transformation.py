from development.helpers import clean_code, clean_name

def parse_positive_cost(raw):
    try:
        cost=float(raw)
        if cost<=0:
            return None
        return cost
    except ValueError:
        return None

def transform_claims(raw_rows, active_tiers, coverage_rates, max_limit):
    approved = []
    rejected = []
    seen_claims = set()
    for row in raw_rows:
        patient_id = clean_code(row["patient_id"])
        if patient_id not in active_tiers:
            rejected.append((row["claim_id"],row["clinic"],"uninsured or inactive policy"))
            continue
        cost = parse_positive_cost(row["cost"])
        if cost is None:
            rejected.append((row["claim_id"],row["clinic"],"invalid or non-positive cost"))
            continue
        if cost > max_limit:
            rejected.append((row["claim_id"],row["clinic"],f"exceeds max limit ({max_limit})"))
            continue
        test_code = clean_code(row["test_code"])
        claim_date = row["date"]
        claim_key = (patient_id, test_code, claim_date)
        if claim_key in seen_claims:
            rejected.append((row["claim_id"],row["clinic"],"duplicate claim for same test and date"))
            continue
        seen_claims.add(claim_key)
        tier = active_tiers[patient_id]
        rate = coverage_rates[tier]
        insurer_pays = round(cost * rate, 2)
        patient_pays = round(cost - insurer_pays, 2)
        clean_record = {
            "claim_id": row["claim_id"],
            "patient_id": patient_id,
            "patient_name": clean_name(row["patient_name"]),
            "test_code": test_code,
            "cost": cost,
            "date": claim_date,
            "clinic": row["clinic"],
            "tier": tier,
            "insurer_pays": insurer_pays,
            "patient_pays": patient_pays
}
        approved.append(clean_record)
    return approved, rejected