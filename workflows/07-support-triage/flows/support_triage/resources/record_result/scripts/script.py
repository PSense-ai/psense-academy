pd = input["proto_data"] or {}
outer = input["proto_header"] or {}
# A lane step that fails (Slack or the ticket service refuses) stops its lane; SCD notes it here.
failed = [f.get("path") for f in outer.get("container_unhandled_failures") or [] if f.get("container") == "route_case"]
lane = next(iter(pd), None) or (failed[0] if failed else None)
data = (pd.get(lane) or {}).get("data") or {}
outcome = data.get("proto_data") if isinstance(data.get("proto_data"), dict) else {}
if lane in failed and not outcome.get("status"):
    outcome = {"critical_bug": {"action": "slack_alert", "status": "alert_failed"},
               "billing": {"action": "billing_ticket", "status": "ticket_failed"},
               "faq": {"action": "draft_reply", "status": "draft_failed"}}.get(lane, {})
# The case comes from the message as it entered the gate: some lane steps drop the header.
case = dict(outer.get("case") or (data.get("proto_header") or {}).get("case") or {})
record = {key: case.get(key) for key in ("from", "subject", "body", "confidence")}
record.update({
    "category": case.get("category") or "other",
    "reason": case.get("reason") or "",
    "action": outcome.get("action") or "none",
    "status": outcome.get("status") or "needs_human",
    "draft_reply": outcome.get("draft") or "",
    "kb_hits": outcome.get("kb_hits"),
    "kb_top_score": outcome.get("kb_top_score"),
    "ticket_id": outcome.get("ticket_id") or "",
    # Draft only: this flow never emails the customer.
    "sent_to_customer": False,
})
case_id = case.get("case_id") or "orphan-unknown"
output["proto_header"] = {"case_id": case_id, **record}
output["body"] = {"case_id": case_id, "update": {"$set": record}}
