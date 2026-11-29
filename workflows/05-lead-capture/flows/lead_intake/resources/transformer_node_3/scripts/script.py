pd = input["proto_data"] or {}
lane = next(iter(pd), None)
data = (pd.get(lane) or {}).get("data") or {}
lane_header = data.get("proto_header") or {}
lane_body = data.get("proto_data")
if lane == "business_alert":
    reply = dict(lane_header.get("lead_reply") or {})
    failed = isinstance(lane_body, dict) and "_psense_error" in lane_body
    reply["alert"] = "failed" if failed else "sent"
else:
    reply = dict(lane_body) if isinstance(lane_body, dict) else {}
    reply["alert"] = "not configured" if lane == "business_quiet" else "not needed"
reply.pop("slack_ready", None)
reply["route"] = "other" if lane == "other" else "business"
output["body"] = reply
