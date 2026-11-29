header = dict(input["proto_header"] or {})
invoice = dict(header.get("invoice") or input["proto_data"] or {})
header["invoice"] = invoice
problems = [str(item) for item in (invoice.get("problems") or [])]
first = problems[0] if problems else "needs a check"
output["proto_header"] = header
output["body"] = {
    "ticket_type": "INVOICE_REVIEW",
    "ticket_name": "Review invoice " + str(invoice.get("invoice_number")) + ": " + first[:100],
    "label": "Invoice for " + str(invoice.get("client_name") or "") + " needs a person",
    "status": "PENDING",
    "priority": 2,
    "user_name": "invoice_create flow",
    "tags": ["invoice", "review"],
    "ticket_config": {"invoice_number": invoice.get("invoice_number")},
    # The whole invoice rides in the ticket, so the reviewer sees every number and every problem.
    "domain_payload": dict(invoice),
}
