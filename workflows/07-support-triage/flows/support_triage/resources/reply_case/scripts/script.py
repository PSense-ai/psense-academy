header = input["proto_header"] or {}
keys = ("case_id", "category", "confidence", "reason", "action", "status", "draft_reply", "kb_hits",
        "kb_top_score", "ticket_id", "sent_to_customer")
output["body"] = {key: header.get(key) for key in keys}
