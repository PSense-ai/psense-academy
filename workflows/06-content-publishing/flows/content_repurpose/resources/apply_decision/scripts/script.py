import os

ticket = input["proto_data"] or {}
header = input["proto_header"] or {}
if isinstance(ticket.get("ticket"), dict):
    ticket = ticket["ticket"]
payload = ticket.get("domain_payload") or {}
# Approve and Reject are the only real decisions. Anything else that ends the wait
# (Resolve, terminate, suspend) counts as not approved, so nothing gets published.
status = str(header.get("hitl_status") or ticket.get("status") or "").split(".")[-1].upper()
decision = {"APPROVED": "approved", "REJECTED": "rejected"}.get(status, "not_approved")
ticket_id = ticket.get("ticket_id") or header.get("hitl_task_id")
linkedin_post = str(payload.get("linkedin_post") or "").strip()
# LinkedIn publishes only when its two settings are in the project's .env file.
linkedin_ready = all(os.environ.get(name) for name in ("LINKEDIN_ACCESS_TOKEN", "LINKEDIN_PERSON_ID"))
if decision != "approved":
    publish = "not approved"
elif not linkedin_post:
    publish = "nothing to post"
elif not linkedin_ready:
    publish = "not configured"
else:
    publish = "ready"
state = {
    "content_id": payload.get("content_id") or f"orphan-{ticket_id}",
    "title": payload.get("title"),
    "url": payload.get("url") or "",
    "linkedin_post": linkedin_post,
    "status": decision,
    "ticket_id": ticket_id,
    "ticket_status": status,
    "decided_by": ticket.get("closed_by_user_id") or ticket.get("claimed_by") or ticket.get("assigned_to") or "",
    "publish": publish,
    "do_publish": publish == "ready",
}
# The same state rides in the body (the gate routes on it) and in the header
# (it survives the LinkedIn step, which replaces the body with its own answer).
output["proto_header"] = {"state": state}
output["body"] = state
