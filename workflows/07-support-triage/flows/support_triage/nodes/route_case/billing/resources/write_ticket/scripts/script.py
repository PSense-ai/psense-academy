header = dict(input["proto_header"] or {})
case = dict(header.get("case") or input["proto_data"] or {})
header["case"] = case
subject = str(case.get("subject") or "")
output["proto_header"] = header
output["body"] = {
    "ticket_type": "BILLING_QUERY",
    "ticket_name": "Billing: " + subject[:120],
    "label": "Billing email from " + str(case.get("from") or ""),
    "status": "PENDING",
    "priority": 2,
    "user_name": "support_triage flow",
    "tags": ["support", "billing"],
    "ticket_config": {"case_id": case.get("case_id")},
    # The whole case rides in the ticket, so the record step can read it back.
    "domain_payload": {key: case.get(key) for key in
                       ("from", "subject", "body", "reason", "confidence", "category", "case_id")},
}
