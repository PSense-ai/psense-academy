header = dict(input["proto_header"] or {})
item = input["proto_data"]
# The loop hands over a list holding one task.
if isinstance(item, list):
    item = item[0] if item else {}
task = dict(item or {})
header["task"] = task
assignee = str(task.get("assignee") or "unassigned")
title = str(task.get("title") or "")
due = str(task.get("due") or "")
output["proto_header"] = header
output["body"] = {
    "ticket_type": "MEETING_TASK",
    "ticket_name": ((assignee + ": ") if assignee != "unassigned" else "") + title[:120],
    "label": "From meeting: " + str(task.get("meeting_title") or "") + (" | due " + due if due else ""),
    "status": "PENDING",
    "priority": {"high": 7, "medium": 4, "low": 1}.get(str(task.get("priority")), 4),
    "user_name": "meeting_tasks flow",
    "tags": ["meeting", str(task.get("meeting_id") or "")],
    "ticket_config": {"record_id": task.get("record_id"), "meeting_id": task.get("meeting_id")},
    "domain_payload": task,
}
