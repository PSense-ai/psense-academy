pd = input["proto_data"] or {}
lane = next(iter(pd), None)
data = (pd.get(lane) or {}).get("data") or {}
lane_header = data.get("proto_header") or {}
body = data.get("proto_data")
outer = input["proto_header"] or {}
# The LinkedIn step hands back only its own answer and drops the header, so the state is also
# read from the message as it entered the gate.
state = dict(lane_header.get("state") or outer.get("state")
             or (body if isinstance(body, dict) and body.get("content_id") else {}))
linkedin = state.get("publish") or "not approved"
linkedin_post_id = ""
if lane == "publish":
    answer = (body.get("result") or {}) if isinstance(body, dict) else {}
    if not isinstance(body, dict) or "_psense_error" in body or not answer.get("post_id"):
        linkedin = "failed"
    else:
        linkedin, linkedin_post_id = "posted", str(answer["post_id"])
# One record per article: the wording, the decision and what was published.
record = {
    "title": state.get("title"),
    "url": state.get("url") or "",
    "linkedin_post": state.get("linkedin_post") or "",
    "status": state.get("status") or "not_approved",
    "ticket_id": state.get("ticket_id"),
    "ticket_status": state.get("ticket_status"),
    "decided_by": state.get("decided_by") or "",
    "publish_linkedin": linkedin,
    "linkedin_post_id": linkedin_post_id,
    "published": linkedin == "posted",
}
content_id = state.get("content_id") or "orphan-unknown"
output["proto_header"] = {"content_id": content_id, **record}
output["body"] = {"content_id": content_id, "update": {"$set": record}}
