answer = input["proto_data"] if isinstance(input["proto_data"], dict) else {}
ticket_id = str(answer.get("ticket_id") or "")
raised = bool(ticket_id) and "_psense_error" not in answer
output["body"] = {"action": "billing_ticket", "status": "ticket_raised" if raised else "ticket_failed",
                  "ticket_id": ticket_id}
