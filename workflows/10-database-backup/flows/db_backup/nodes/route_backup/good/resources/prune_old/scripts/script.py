import os
import re
from datetime import datetime, timedelta

KEEP_DAYS = int(os.environ.get("BACKUP_KEEP_DAYS", "").strip() or 30)

header = dict(input["proto_header"] or {})
backup = dict(header.get("backup") or input["proto_data"] or {})
# Rotation: remove this flow's own archives older than KEEP_DAYS, judged by the date in the file name.
# Only files named backup-YYYYMMDD-HHMMSS-mmm.json.gz (or .failed) in the two backup folders are ever touched.
pattern = re.compile(r"^backup-(\d{8})-\d{6}-\d{3}\.json\.gz(\.failed)?$")
cutoff = (datetime.now() - timedelta(days=KEEP_DAYS)).strftime("%Y%m%d")
pruned, kept = [], 0
for label, folder in (("primary", backup.get("folder")), ("offsite", backup.get("offsite_folder"))):
    for name in sorted(os.listdir(folder)):
        match = pattern.match(name)
        if match and os.path.isfile(os.path.join(folder, name)):
            if match.group(1) < cutoff:
                os.remove(os.path.join(folder, name))
                pruned.append(label + "/" + name)
            else:
                kept += 1
backup.update(pruned=pruned, archives_kept=kept)
header["backup"] = backup
output["proto_header"] = header
output["body"] = backup
