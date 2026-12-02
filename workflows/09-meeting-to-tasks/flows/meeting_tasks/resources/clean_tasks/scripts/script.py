import hashlib
import re

pd = input["proto_data"] or {}
meeting = pd.get("meeting") or {}
flat = re.sub(r"\s+", " ", str(meeting.get("transcript") or "")).lower()
extracted = pd.get("extracted")
extract_failed = not isinstance(extracted, dict) or not isinstance(extracted.get("tasks"), list)
tasks, seen = [], set()
for raw in [t for t in ([] if extract_failed else extracted["tasks"]) if isinstance(t, dict)]:
    title = re.sub(r"\s+", " ", str(raw.get("title") or "")).strip()
    # The same wording in the same meeting always gives the same id.
    record_id = "T-" + hashlib.sha1((str(meeting.get("meeting_id")) + "|" + title.lower()).encode("utf-8")).hexdigest()[:10]
    if len(title) < 3 or record_id in seen:
        continue
    seen.add(record_id)
    assignee, priority = str(raw.get("assignee") or "").strip(), str(raw.get("priority") or "").strip().lower()
    evidence = re.sub(r"\s+", " ", str(raw.get("evidence") or "")).strip()
    tasks.append({"record_id": record_id, "kind": "task", "meeting_id": meeting.get("meeting_id"),
                  "meeting_title": meeting.get("title"), "held_on": meeting.get("held_on"), "title": title,
                  # A name the transcript never mentions is not trusted.
                  "assignee": assignee if assignee.lower() not in ("", "unassigned") and assignee.lower() in flat else "unassigned",
                  "due": str(raw.get("due") or "").strip(),
                  "priority": priority if priority in ("high", "medium", "low") else "medium",
                  # evidence_found is true when the quoted sentence really is in the transcript.
                  "evidence": evidence, "evidence_found": bool(evidence) and evidence.lower().strip(" .\"'") in flat})
output["proto_header"] = {"meeting": meeting, "tasks": tasks, "extract_failed": extract_failed}
output["body"] = {"meeting_id": meeting.get("meeting_id")}
