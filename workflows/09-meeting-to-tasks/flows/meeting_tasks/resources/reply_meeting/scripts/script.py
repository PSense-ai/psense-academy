header = input["proto_header"] or {}
keys = ("meeting_id", "source", "status", "tasks_found", "tickets_created", "slack_summary", "tasks", "heard")
output["body"] = {key: header.get(key) for key in keys}
