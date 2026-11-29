import os

header = input["proto_header"] or {}
set_up = os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/")
# No new ticket, or no Slack address in .env: nobody is told.
output["body"] = {"slack_summary": "not set up" if header.get("made") and not set_up else "none"}
