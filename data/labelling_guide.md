# ClaimFast labelling guide
- Choose exactly one claim_type: own_damage, third_party_liability, theft, total_loss, glass_only, not_a_claim.
- not_a_claim applies to servicing, renewal, NCB and general policy enquiries without an incident.
- theft applies when property/vehicle is reported stolen; glass_only only when glass damage is the sole loss. If both glass and another item are missing, flag ambiguity for human review; dataset examples use the dominant theft cue.
- Injury explicitly mentioned => injury_reported=true and urgency=high. Explicit no injury => false; otherwise null.
- Vehicle undrivable and unsafe => urgency=high. Otherwise use medium for an active claim with meaningful damage/theft; low for minor glass-only or non-claim.
- police_report_filed is true only when explicitly filed/registered, false only when explicitly not filed, otherwise null.
- Missing fields are null. Do not infer policy number, date, location, registration or amount.
- Dates use YYYY-MM-DD; registration is uppercase with no spaces; amount is integer INR.
- Synthetic records only; no real customer information. A second reviewer must independently check at least 20 records before final submission.
