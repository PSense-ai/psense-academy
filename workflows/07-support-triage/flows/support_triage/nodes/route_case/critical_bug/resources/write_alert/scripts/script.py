import os

header = dict(input["proto_header"] or {})
case = dict(header.get("case") or input["proto_data"] or {})
header["case"] = case
url = os.environ.get("SLACK_WEBHOOK_URL", "")
# The secret part of the webhook URL is its path; it is handed to the HTTP node here
# so it is never saved in a node file.
header["path_params"] = {"slack_path": url.split("/services/", 1)[-1].strip("/")}
header["headers"] = {"Content-Type": "application/json"}
output["proto_header"] = header
output["body"] = {"text": "Critical support email from " + str(case.get("from")) + "\nSubject: " + str(case.get("subject"))
                  + "\nWhy: " + str(case.get("reason")) + "\nCase: " + str(case.get("case_id"))}
