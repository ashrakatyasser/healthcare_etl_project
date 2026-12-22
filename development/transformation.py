def parse_positive_cost(raw):
    try:
        cost=float(raw)
        if cost<=0:
            return None
        return cost
    except ValueError:
        return None

def transform_claims(raw_rows,active_tiers, coverage_rates, max_limit):
    approved=[]
    rejected=[]
    for row in raw_rows:
        patient_id=row["patient_id"]
        if patient_id not in active_tiers:
            rejected.append((row["claim_id"],row["clinic"],"uninsured or inactive policy"))
            continue
        cost=parse_positive_cost(row["cost"])
        if cost is None :
            rejected.append((row["claim_id"],row["clinic"],"invalid or non-positive cost"))
            continue
        if cost>max_limit:
            rejected.append((row["claim_id"],row["clinic"],f"exceeds max limit {max_limit}"))
            continue
    return approved, rejected
