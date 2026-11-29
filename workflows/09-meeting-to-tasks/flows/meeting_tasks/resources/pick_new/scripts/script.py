header = dict(input["proto_header"] or {})
pd = input["proto_data"] or {}
result = pd.get("operation_result") if isinstance(pd.get("operation_result"), dict) else {}
existing = result.get("documents") if isinstance(result.get("documents"), list) else []
lookup_failed = "_psense_error" in pd
# A meeting with stored tasks was handled before: nothing new is created for it.
# A meeting whose model answer could not be read stored no task, so it can be sent again.
already = any(isinstance(doc, dict) and doc.get("kind") == "task" for doc in existing)
tasks = header.get("tasks") or []
new_tasks = [] if (already or lookup_failed) else list(tasks)
header["already_processed"] = already
header["lookup_failed"] = lookup_failed
header["new_tasks"] = new_tasks
output["proto_header"] = header
output["body"] = {"new_tasks": new_tasks}
