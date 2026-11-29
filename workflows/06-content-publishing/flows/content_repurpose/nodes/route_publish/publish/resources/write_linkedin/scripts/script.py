import os

header = dict(input["proto_header"] or {})
state = dict(header.get("state") or input["proto_data"] or {})
header["state"] = state
output["proto_header"] = header
output["body"] = {"person_id": os.environ.get("LINKEDIN_PERSON_ID", ""), "text": state.get("linkedin_post") or ""}
