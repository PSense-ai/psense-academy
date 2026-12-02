pd = input["proto_data"] or {}
outer = input["proto_header"] or {}
# A lane step that fails (the copy, or Slack refusing the alert) stops its lane; SCD notes it here.
stopped = [f.get("path") for f in outer.get("container_unhandled_failures") or [] if f.get("container") == "route_backup"]
lane = next(iter(pd), None) or (stopped[0] if stopped else "quiet")
data = (pd.get(lane) or {}).get("data") or {}
body = data.get("proto_data")
failed = lane in stopped or (isinstance(body, dict) and "_psense_error" in body)
backup = dict((data.get("proto_header") or {}).get("backup") or outer.get("backup") or {})
problems = list(backup.get("problems") or [])
if lane == "good" and (failed or not backup.get("offsite_ok")):
    status, alert = "offsite_failed", "not sent"
    problems.append("the archive is good, but the second copy could not be made")
elif lane == "good":
    status, alert = "backed_up", "not needed"
elif lane == "bad":
    status, alert = "backup_failed", "failed" if failed else "sent"
else:
    status, alert = "backup_failed", "not set up"
# Only file names and numbers are logged: the log never shows where this computer keeps its files.
keys = ("created_at", "trigger", "file_name", "databases", "collections", "documents", "documents_read_back",
        "size_bytes", "previous_size_bytes", "min_bytes", "pruned", "archives_kept")
record = {key: backup.get(key) for key in keys}
record.update(status=status, alert=alert, problems=problems)
backup_id = backup.get("backup_id") or "B-unknown"
output["proto_header"] = {"backup_id": backup_id, **record}
output["body"] = {"backup_id": backup_id, "update": {"$set": record}}
