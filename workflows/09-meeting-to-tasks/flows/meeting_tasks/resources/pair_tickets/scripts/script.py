import os

header = dict(input["proto_header"] or {})
pd = input["proto_data"] or {}
slots = pd.get("body") if isinstance(pd.get("body"), list) else []
created = []
for index, task in enumerate(header.get("new_tasks") or []):
    slot = slots[index] if index < len(slots) and isinstance(slots[index], dict) else {}
    data = slot.get("data") if isinstance(slot.get("data"), dict) else {}
    body = data.get("proto_data") if "proto_data" in data else slot
    body = body if isinstance(body, dict) else {}
    ticket_id = "" if "_psense_error" in body else str(body.get("ticket_id") or "")
    created.append(dict(task, ticket_id=ticket_id, status="open" if ticket_id else "ticket_failed"))
made = len([row for row in created if row["ticket_id"]])
if header.get("lookup_failed"):
    status = "lookup_failed"
elif header.get("already_processed"):
    status = "already_processed"
elif header.get("extract_failed"):
    status = "extract_failed"
elif not header.get("tasks"):
    status = "no_tasks"
else:
    status = "tasks_created" if made == len(created) else "partly_failed"
# The summary lane is used only when tickets were made and a Slack webhook address is in the project's .env file.
slack_ready = made > 0 and os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/")
header.update(created=created, made=made, status=status, slack_ready=slack_ready)
output["proto_header"] = header
output["body"] = {"status": status, "made": made, "slack_ready": slack_ready}
