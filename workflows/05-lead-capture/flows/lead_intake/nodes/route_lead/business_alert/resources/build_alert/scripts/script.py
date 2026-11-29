import os

lead = dict(input["proto_data"] or {})
header = dict(input["proto_header"] or {})
url = os.environ.get("SLACK_WEBHOOK_URL", "")
# The secret part of the webhook URL is its path. It is read from the run's
# environment and handed to the HTTP node here, so it is never saved in a node file.
header["path_params"] = {"slack_path": url.split("/services/", 1)[-1].strip("/")}
header["headers"] = {"Content-Type": "application/json"}
# The HTTP node replaces the body with Slack's answer, so keep the reply here.
header["lead_reply"] = lead
status = "new" if lead.get("is_new") else "returning"
phone = lead.get("phone") or "no phone"
output["proto_header"] = header
output["body"] = {"text": f"Business lead ({status}): {lead.get('company')} | {lead.get('email')} | {phone}"}
