import os

p = input["proto_data"] or {}
FIELDS = ("invoice_number", "task_id", "project", "milestone", "client_id", "client_name", "client_email",
          "currency", "hourly_rate", "logged_hours", "discount_pct", "tax_pct", "subtotal", "discount_amount",
          "tax_amount", "total_due", "amount_minor", "problems")
invoice = {key: p.get(key) for key in FIELDS}
for key in ("task_id", "project", "milestone", "client_id", "client_name"):
    invoice[key] = str(p.get(key) or "").strip()
invoice["valid"] = not invoice["problems"]
# The notice lane is used only when a Slack webhook address is in the project's .env file.
invoice["slack_ready"] = os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/")
# The invoice rides in the header too, so the steps after the gate can read it back.
output["proto_header"] = {"invoice": invoice}
output["body"] = invoice
