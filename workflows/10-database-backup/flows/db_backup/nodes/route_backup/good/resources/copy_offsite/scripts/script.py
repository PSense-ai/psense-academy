import os
import shutil

header = dict(input["proto_header"] or {})
backup = dict(header.get("backup") or input["proto_data"] or {})
# The second folder stands in for storage elsewhere (another disk, a network share).
offsite = os.environ.get("BACKUP_OFFSITE_DIR", "").strip() or os.path.join(os.path.expanduser("~"), "psense_backups", "offsite")
os.makedirs(offsite, exist_ok=True)
copy = os.path.join(offsite, str(backup.get("file_name")))
shutil.copy2(str(backup.get("path")), copy)
backup.update(offsite_folder=offsite, offsite_ok=os.path.getsize(copy) == backup.get("size_bytes"))
header["backup"] = backup
output["proto_header"] = header
output["body"] = backup
