import os

header = input["proto_header"] or {}
result = (input["proto_data"] or {}).get("operation_result") or {}
keys = ("email", "company", "phone", "is_business_email")
reply = {key: header.get(key) for key in keys}
reply["is_new"] = bool(result.get("upserted_id"))
# True only when a Slack webhook URL was given to this run; the gate routes on it.
reply["slack_ready"] = os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/")
output["body"] = reply
