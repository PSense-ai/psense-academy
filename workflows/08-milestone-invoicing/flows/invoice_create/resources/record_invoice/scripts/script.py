pd = input["proto_data"] or {}
outer = input["proto_header"] or {}
# A lane step that fails (Slack or the ticket service refuses) stops its lane; SCD notes it here.
failed = [f.get("path") for f in outer.get("container_unhandled_failures") or [] if f.get("container") == "route_invoice"]
lane = next(iter(pd), None) or (failed[0] if failed else None)
data = (pd.get(lane) or {}).get("data") or {}
outcome = data.get("proto_data") if isinstance(data.get("proto_data"), dict) else {}
if lane in failed and not outcome.get("status"):
    outcome = {"review": {"status": "review_ticket_failed", "slack_notice": "none"},
               "notify": {"status": "ready_to_send", "slack_notice": "failed"}}.get(lane, {})
# The invoice comes from the message as it entered the gate: some lane steps drop the header.
invoice = dict(outer.get("invoice") or (data.get("proto_header") or {}).get("invoice") or {})
record = {key: value for key, value in invoice.items() if key != "slack_ready"}
status = outcome.get("status") or "needs_review"
# Safety net: an invoice with a problem is never marked ready, whatever lane it came through.
if invoice.get("problems") and status == "ready_to_send":
    status = "needs_review"
record.update(status=status, ticket_id=outcome.get("ticket_id") or "",
              slack_notice=outcome.get("slack_notice") or "none",
              sent_to_client=False)  # this flow stores the invoice; it never sends it to the client
number = invoice.get("invoice_number") or "INV-unknown"
output["proto_header"] = {"invoice_number": number, **record}
output["body"] = {"invoice_number": number, "update": {"$set": record}}
