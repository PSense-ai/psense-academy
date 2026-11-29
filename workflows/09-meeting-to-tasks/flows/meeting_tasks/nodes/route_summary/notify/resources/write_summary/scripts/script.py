import os

header = dict(input["proto_header"] or {})
meeting = header.get("meeting") or {}
url = os.environ.get("SLACK_WEBHOOK_URL", "")
# The secret part of the webhook URL is its path; it is handed to the HTTP node here
# so it is never saved in a node file.
header["path_params"] = {"slack_path": url.split("/services/", 1)[-1].strip("/")}
header["headers"] = {"Content-Type": "application/json"}
lines = ["- " + ("" if t.get("assignee") == "unassigned" else str(t.get("assignee")) + ": ") + str(t.get("title"))
         + (" (due " + str(t.get("due")) + ")" if t.get("due") else "") for t in header.get("created") or [] if t.get("ticket_id")]
output["proto_header"] = header
output["body"] = {"text": str(header.get("made")) + " new tasks from the meeting " + str(meeting.get("title"))
                  + (" (" + str(meeting.get("held_on")) + ")" if meeting.get("held_on") else "") + "\n" + "\n".join(lines)}
