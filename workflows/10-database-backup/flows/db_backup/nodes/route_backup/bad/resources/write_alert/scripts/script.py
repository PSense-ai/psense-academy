import os

header = dict(input["proto_header"] or {})
backup = dict(header.get("backup") or input["proto_data"] or {})
header["backup"] = backup
url = os.environ.get("SLACK_WEBHOOK_URL", "")
# The secret part of the webhook address is its path; it is handed to the HTTP node here,
# so it is never saved in a node file.
header["path_params"] = {"slack_path": url.split("/services/", 1)[-1].strip("/")}
header["headers"] = {"Content-Type": "application/json"}
output["proto_header"] = header
output["body"] = {"text": "Database backup FAILED, " + str(backup.get("created_at")) + "\n"
                  + "\n".join("- " + str(item) for item in (backup.get("problems") or []))
                  + "\nFile: " + str(backup.get("file_name"))}
