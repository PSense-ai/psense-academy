header = input["proto_header"] or {}
keys = ("backup_id", "status", "trigger", "file_name", "size_bytes", "databases", "collections", "documents",
        "documents_read_back", "pruned", "archives_kept", "alert", "problems")
output["body"] = {key: header.get(key) for key in keys}
