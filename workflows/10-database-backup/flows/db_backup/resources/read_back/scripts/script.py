import gzip
import os

header = dict(input["proto_header"] or {})
backup = dict(header.get("backup") or input["proto_data"] or {})
path = str(backup.get("path") or "")
size = os.path.getsize(path) if path and os.path.isfile(path) else 0
problems, read_back = [], 0
if backup.get("dump_error"):
    problems.append("the export failed: " + str(backup["dump_error"]))
if not size:
    problems.append("no archive file was written")
else:
    # An unchecked backup is not a backup: open the file again and read every document in it.
    try:
        from bson import json_util
        with gzip.open(path, "rt", encoding="utf-8") as archive:
            read_back = sum(1 for line in archive if json_util.loads(line).get("doc") is not None)
    except Exception as error:
        problems.append("the archive cannot be read back: " + type(error).__name__ + ": " + str(error)[:200])
    if read_back != backup.get("documents"):
        problems.append(f"the archive holds {read_back} documents but {backup.get('documents')} were exported")
    if size < int(backup.get("min_bytes") or 0):
        problems.append(f"the archive is only {size} bytes, under the minimum of {backup.get('min_bytes')}")
backup.update(size_bytes=size, documents_read_back=read_back, problems=problems)
header["backup"] = backup
output["proto_header"] = header
output["body"] = backup
