answer = input["proto_data"] if isinstance(input["proto_data"], dict) else {}
ticket_id = str(answer.get("ticket_id") or "")
raised = bool(ticket_id) and "_psense_error" not in answer
output["body"] = {"status": "needs_review" if raised else "review_ticket_failed", "ticket_id": ticket_id,
                  "slack_notice": "none"}
