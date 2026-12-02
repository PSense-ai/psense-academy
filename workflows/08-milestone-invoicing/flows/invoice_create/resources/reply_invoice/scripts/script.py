header = input["proto_header"] or {}
keys = ("invoice_number", "status", "client_name", "client_email", "currency", "hourly_rate", "logged_hours",
        "discount_pct", "tax_pct", "subtotal", "discount_amount", "tax_amount", "total_due", "problems",
        "ticket_id", "slack_notice", "sent_to_client")
output["body"] = {key: header.get(key) for key in keys}
