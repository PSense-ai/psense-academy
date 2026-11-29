import os

header = dict(input["proto_header"] or {})
invoice = dict(header.get("invoice") or input["proto_data"] or {})
header["invoice"] = invoice
url = os.environ.get("SLACK_WEBHOOK_URL", "")
# The secret part of the webhook URL is its path; it is handed to the HTTP node here
# so it is never saved in a node file.
header["path_params"] = {"slack_path": url.split("/services/", 1)[-1].strip("/")}
header["headers"] = {"Content-Type": "application/json"}
output["proto_header"] = header
output["body"] = {"text": "Invoice " + str(invoice.get("invoice_number")) + " is ready to send"
                  + "\nClient: " + str(invoice.get("client_name")) + ", " + str(invoice.get("client_email"))
                  + "\nMilestone: " + str(invoice.get("project")) + ", " + str(invoice.get("milestone"))
                  + "\nTotal due: " + str(invoice.get("total_due")) + " " + str(invoice.get("currency"))
                  + " (subtotal " + str(invoice.get("subtotal")) + ", discount " + str(invoice.get("discount_amount"))
                  + ", tax " + str(invoice.get("tax_amount")) + ")"}
