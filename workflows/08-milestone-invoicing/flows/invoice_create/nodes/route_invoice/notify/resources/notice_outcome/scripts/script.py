answer = input["proto_data"]
# The HTTP step hands back Slack's answer; a refused call carries _psense_error.
failed = isinstance(answer, dict) and "_psense_error" in answer
output["body"] = {"status": "ready_to_send", "slack_notice": "failed" if failed else "sent"}
