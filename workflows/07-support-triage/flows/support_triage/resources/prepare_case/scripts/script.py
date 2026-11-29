import hashlib
import os

pd = input["proto_data"] or {}
triage = pd.get("triage") or {}
sender, subject, body = (str(pd.get(key) or "").strip() for key in ("from", "subject", "body"))
case = {
    # The same email always gets the same case id, so sending it again updates its record.
    "case_id": "S-" + hashlib.sha1(f"{sender}|{subject}|{body}".lower().encode("utf-8")).hexdigest()[:10],
    "from": sender,
    "subject": subject,
    "body": body,
    "category": pd.get("category") or "other",
    "confidence": triage.get("confidence"),
    "reason": str(triage.get("reason") or ""),
    "query": pd.get("query") or "",
    # The alert lane is used only when a Slack webhook address is in the project's .env file.
    "slack_ready": os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/"),
}
# The case rides in the header too, so the steps after the gate can read it back.
output["proto_header"] = {"case": case}
output["body"] = case
