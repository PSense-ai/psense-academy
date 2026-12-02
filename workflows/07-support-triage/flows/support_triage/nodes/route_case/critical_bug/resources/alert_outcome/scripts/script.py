answer = input["proto_data"]
# The HTTP step hands back Slack's answer; a refused call carries _psense_error.
failed = isinstance(answer, dict) and "_psense_error" in answer
output["body"] = {"action": "slack_alert", "status": "alert_failed" if failed else "escalated"}
