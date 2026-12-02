import gzip
import os

pd = input["proto_data"] or {}
backup = dict(pd.get("backup") or {})
# Where and what to back up comes from the settings in .env, never from the request.
folder = os.environ.get("BACKUP_DIR", "").strip() or os.path.join(os.path.expanduser("~"), "psense_backups", "primary")
wanted = [name.strip() for name in os.environ.get("BACKUP_DATABASES", "").split(",") if name.strip()]
path, counts, error = os.path.join(folder, str(backup.get("file_name"))), {}, ""
try:
    from bson import json_util
    from pymongo import MongoClient
    os.makedirs(folder, exist_ok=True)
    client = MongoClient(os.environ.get("BACKUP_MONGO_URI", "").strip() or "mongodb://localhost:27017", serverSelectionTimeoutMS=5000)
    databases = wanted or [name for name in client.list_database_names() if name not in ("admin", "config", "local")]
    with gzip.open(path, "wt", encoding="utf-8") as archive:  # one line per document
        for db in databases:
            for name in sorted(client[db].list_collection_names()):
                counts[db + "." + name] = 0
                for doc in client[db][name].find({}):
                    archive.write(json_util.dumps({"db": db, "collection": name, "doc": doc}) + "\n")
                    counts[db + "." + name] += 1
    client.close()
except Exception as problem:
    # A failed export must still reach the check and the alert, so it is recorded, not raised.
    error = type(problem).__name__ + ": " + str(problem)[:300]
backup.update(folder=folder, path=path, databases=len({key.split(".")[0] for key in counts}), collections=len(counts),
              documents=sum(counts.values()), dump_error=error)
output["proto_header"] = {"backup": backup}
output["body"] = backup
