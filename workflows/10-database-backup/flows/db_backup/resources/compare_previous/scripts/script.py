import os
import re

header = dict(input["proto_header"] or {})
backup = dict(header.get("backup") or input["proto_data"] or {})
problems, size = list(backup.get("problems") or []), int(backup.get("size_bytes") or 0)
folder, name = str(backup.get("folder") or ""), str(backup.get("file_name") or "")
pattern = re.compile(r"^backup-\d{8}-\d{6}-\d{3}\.json\.gz$")
earlier = sorted(n for n in os.listdir(folder) if pattern.match(n) and n < name) if os.path.isdir(folder) else []
if earlier and size:
    previous = os.path.getsize(os.path.join(folder, earlier[-1]))
    backup["previous_size_bytes"] = previous
    # A backup that suddenly shrinks by half or more is suspicious: data may have been lost.
    if size * 2 < previous:
        problems.append(f"the archive is less than half the size of the previous one ({size} against {previous} bytes)")
ok = not problems
if not ok and size:
    # A bad archive is kept for inspection under another name, so it is never taken for a backup.
    os.replace(backup["path"], backup["path"] + ".failed")
    backup["file_name"], backup["path"] = name + ".failed", backup["path"] + ".failed"
slack_ready = os.environ.get("SLACK_WEBHOOK_URL", "").startswith("https://hooks.slack.com/services/")
backup.update(problems=problems, ok=ok, slack_ready=slack_ready)
header["backup"] = backup
output["proto_header"] = header
output["body"] = backup
