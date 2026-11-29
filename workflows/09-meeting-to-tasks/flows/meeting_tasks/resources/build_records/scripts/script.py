pd = input["proto_data"] or {}
outer = input["proto_header"] or {}
# A lane step that fails (Slack refuses) stops its lane; SCD notes it here.
failed = [f.get("path") for f in outer.get("container_unhandled_failures") or [] if f.get("container") == "route_summary"]
lane = next(iter(pd), None) or (failed[0] if failed else None)
data = (pd.get(lane) or {}).get("data") or {}
outcome = data.get("proto_data") if isinstance(data.get("proto_data"), dict) else {}
# The meeting comes from the message as it entered the gate: some lane steps drop the header.
header = outer if outer.get("meeting") else (data.get("proto_header") or {})
slack = outcome.get("slack_summary") or ("failed" if lane in failed else "none")
meeting, status, created = header.get("meeting") or {}, header.get("status"), header.get("created") or []
found, meeting_id = header.get("tasks") or [], meeting.get("meeting_id") or "unknown"
summary = {"record_id": "M-" + meeting_id, "kind": "meeting", "meeting_id": meeting_id,
           "meeting_title": meeting.get("title"), "held_on": meeting.get("held_on")}
if status not in ("already_processed", "lookup_failed"):
    # A repeat of a handled meeting leaves its first result untouched.
    summary.update(status=status, tasks_found=len(found), tickets_created=header.get("made"), slack_summary=slack,
                   source=meeting.get("source"), transcript=meeting.get("transcript"))
output["proto_header"] = {
    "meeting_id": meeting_id, "source": meeting.get("source"), "status": status,
    # For a recording, the reply shows what the speech model heard.
    "heard": meeting.get("transcript") if meeting.get("source") == "audio" else None,
    "tasks_found": len(found), "tickets_created": header.get("made"), "slack_summary": slack,
    "tasks": [{key: row.get(key) for key in ("title", "assignee", "due", "priority", "evidence_found", "ticket_id")}
              for row in (created or found)]}
output["body"] = {"documents": [summary] + created}
